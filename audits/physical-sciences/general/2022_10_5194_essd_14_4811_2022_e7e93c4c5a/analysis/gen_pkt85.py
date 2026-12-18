import json, subprocess, pathlib, sys, textwrap
root = pathlib.Path("/tmp/apr-swarm-work/paper_b57311435354/data/papers/10_5194_essd_14_4811_2022_e7e93c4c5a")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")

def A(quote, location, kind="text"):
    assert quote in paper, quote
    return {"exact_quote": quote, "location": location, "source_kind": kind}

script1 = '''# Table 5 (2012-2021): hybrid total = DGVM SLAND 3.1 - bookkeeping ELUC 1.2 = 1.9
# DGVM-only total = DGVM SLAND 3.1 - DGVM ELUC 1.6 = 1.5
# Methods cite lost sink capacity as about 0.4; Appendix D4 gives 0.9 (Obermeier) and 0.7 (OSCAR)
hybrid_total = 3.1 - 1.2
dgvm_total = 3.1 - 1.6
print(f"hybrid_total_2012_2021={hybrid_total:.2f}")
print(f"dgvm_only_total_2012_2021={dgvm_total:.2f}")
print(f"hybrid_minus_dgvm_only={hybrid_total-dgvm_total:.2f}")
print(f"hybrid_overstatement_percent_vs_dgvm={(hybrid_total-dgvm_total)/dgvm_total*100:.1f}")
print(f"dgvm_eluc_minus_bookkeeping_eluc={1.6-1.2:.2f}")
print(f"obermeier_loss_minus_methods_value={0.9-0.4:.2f}")
print(f"oscar_loss_minus_methods_value={0.7-0.4:.2f}")
'''

script2 = '''# Table A8, 2012-2021 (GtC/yr, emission sign convention):
# bookkeeping ELUC 1.24; DGVM SLAND on non-intact forest -1.81; NGHGI -0.54
# DGVM forest mapping reported -0.56; ORCHIDEE-MICT all-non-intact-land mapping +0.60
dgvm_mapping_reported = -0.56
orchidee_mapping = 0.60
nghgi = -0.54
print(f"dgvm_mapping_minus_nghgi={dgvm_mapping_reported-nghgi:.2f}")
print(f"orchidee_mapping_minus_nghgi={orchidee_mapping-nghgi:.2f}")
print(f"swing_between_mappings={orchidee_mapping-dgvm_mapping_reported:.2f}")
print(f"dgvm_mapping_check_1.24-1.81={1.24-1.81:.2f}")
print(f"signs_opposite={dgvm_mapping_reported<0 and orchidee_mapping>0}")
'''

script3 = '''# Paper numbers: ELUC 2012-2021 average 1.2 +- 0.7; ELUC 2022 estimate 1.1; ELUC 2021 1.1
avg_2012_2021 = 1.2
estimate_2022 = 1.1
estimate_2021 = 1.1
uncertainty = 0.7
diff = avg_2012_2021 - estimate_2022
print(f"average_2012_2021_minus_2022={diff:.2f}")
print(f"percent_lower={(diff/avg_2012_2021)*100:.1f}")
print(f"difference_in_uncertainty_units={diff/uncertainty:.3f}")
print(f"difference_2022_minus_2021={estimate_2022-estimate_2021:.2f}")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert p.returncode==0, p.stderr
    return p.stdout

s1out, s2out, s3out = run(script1), run(script2), run(script3)
print(s1out); print(s2out); print(s3out)

ticket1 = {
  "violation_type": "math_derivation_error",
  "severity": "high",
  "title": "Hybrid land-flux total mixes definitions, and the lost-sink term is cited at a value below the paper's own Appendix D4 estimates",
  "summary": "The headline total flow into land for 2012-2021 is calculated by subtracting bookkeeping land-use emissions from a vegetation-model land sink that uses pre-industrial land cover. The vegetation models' own internally consistent total is 0.4 GtC per year lower. The methods text puts the missing lost-sink-capacity term at about 0.4 GtC per year and points to Appendix D4, but Appendix D4 estimates that term at 0.9 (and 0.7 in a second estimate) for 2009-2018. The paper does note that the term is not accounted for, yet it still presents the hybrid 1.9 GtC per year total, and interprets the near-zero budget imbalance, without reconciling why the cited loss value is roughly half the Appendix D4 value. The stated uncertainty covers the 0.4 gap, so the separate sink and emission estimates are not overturned, but the central total is biased upward relative to a like-for-like calculation.",
  "headline": "The main land uptake total mixes two accounting methods and is likely too high",
  "impact_tier": "major",
  "claim_ids": ["C5", "C2"],
  "direction": "weakens",
  "anchors": [
    A("to a 1.9 ± 0.9 GtC yr−1 sink during 2012–2021 (Table 5).", "Results Section 3.7.2 and Table 5", "text"),
    A("from the DGVMs alone (1.5 ± 0.5 GtC yr−1) are consistent", "Results Section 3.7.2", "text"),
    A("0.4 ± 0.3 GtC yr−1; see Sect. 2.7 and Appendix D4", "Appendix C2.2, DGVM land-use emissions", "text"),
    A("sink capacity amounts to 0.9 ± 0.3 GtC yr−1 on average over", "Appendix D4", "text"),
    A("2009–2018 and 42 ± 16 GtC accumulated between 1850 and", "Appendix D4", "text"),
    A("S2 is used to estimate the land sink component of the", "Appendix C4.1", "text"),
    A("This term is not accounted for in our global carbon budget estimate.", "Appendix D4", "text")
  ],
  "math_or_logic_trace": "Table 5 for 2012-2021: hybrid total = 3.1 - 1.2 = 1.9; DGVM-only total = 3.1 - 1.6 = 1.5; difference = 0.4 GtC/yr (26.7% of 1.5). That 0.4 equals DGVM ELUC minus bookkeeping ELUC (1.6-1.2) and equals the methods value for lost sink capacity. Appendix D4 instead reports 0.9 +/- 0.3 (Obermeier et al., 2009-2018 average) and 0.7 +/- 0.6 (OSCAR), i.e. 0.5 and 0.3 above the methods value. The whole DGVM-bookkeeping gap therefore cannot be identified with the Appendix D4 loss term without also implying DGVM direct emissions are 0.3-0.5 below bookkeeping direct emissions, which is never stated. S2 (used for the sink) holds land cover at pre-industrial values, while S3 (actual land cover) was not used in the budget, so the hybrid subtracts a no-loss-change emission from a counterfactual-cover sink.",
  "verification_script": script1,
  "verification_stdout": s1out,
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "other",
  "severity": "high",
  "title": "National-inventory reconciliation flips sign under the paper's alternative all-land mapping in Table A8",
  "summary": "The main text says that adding the sink on managed forests reduces land-use emissions from a 1.2 GtC source to a 0.6 GtC sink, very similar to the national inventory estimate, and the Discussion repeats that the gap was successfully reconciled. That match uses only the forest-sink component from the vegetation models. The paper's own Table A8 also gives an alternative mapping, using all non-intact land from a second model, of +0.60 GtC per year, a source rather than a sink. That alternative is 1.14 GtC per year away from the inventory value and has the opposite sign. The appendix explains that the two models draw the unmanaged and managed areas very differently, about 27 versus under 10 million square kilometres unmanaged and 22 versus 32 managed. A reconciliation that changes sign with the area mapping is not robust, yet the main-text success claim does not mention the alternative.",
  "headline": "The match with national inventories depends on which land map is chosen, and can change sign",
  "impact_tier": "major",
  "claim_ids": ["C5"],
  "direction": "weakens",
  "anchors": [
    A("of 1.2 GtC to a sink of 0.6 GtC, which is very similar to", "Results Section 3.2.2 and Table 9", "text"),
    A("successfully reconciled the large gap between our ELUC estimate and the land-use flux from NGHGIs using the approach", "Discussion Section 5", "text"),
    A("ELUC plus SLAND on non-intact lands is a larger source estimated by ORCHIDEE-MICT compared to NGHGI.", "Appendix C2.3", "text"),
    A("|  | considering all non-intact land | from ORCHIDEE-MICT | 0.90 | 0.60 |", "Table A8", "table"),
    A("with about 27 × 106 km2, is estimated to be substantially", "Appendix C2.3 and Table A8", "text"),
    A("we estimate that 1.8 GtC yr−1 of SLAND", "Results Section 3.2.2 and Table 9", "text")
  ],
  "math_or_logic_trace": "Table A8, 2012-2021, emission sign convention: DGVM forest mapping is reported as -0.56 versus national inventories -0.54, a difference of only -0.02, so that mapping reconciles. The ORCHIDEE-MICT all-non-intact-land mapping in the same table is +0.60, which minus (-0.54) equals +1.14, and the swing between the two mappings is 0.60-(-0.56)=1.16 GtC/yr with opposite signs. Check of the forest mapping: 1.24-1.81=-0.57, consistent with the reported -0.56 after rounding. The appendix attributes the difference to unmanaged area about 27 versus less than 10 and managed forest area 22 versus 32 million km2, so the main-text reconciliation is mapping-dependent on a scale comparable to the fluxes themselves.",
  "verification_script": script2,
  "verification_stdout": s2out,
  "related_flag_ids": []
}

ticket3 = {
  "violation_type": "non_significant_spin",
  "severity": "low",
  "title": "2022 land-use emissions are described as substantially lower although the paper's value is 0.1 GtC per year below the decade average",
  "summary": "The 2022 projection paragraph says the preliminary land-use estimate is substantially lower than the 2012-2021 average. The paper's own numbers are 1.1 GtC per year for 2022 and 1.2 +/- 0.7 GtC per year for the 2012-2021 average, a difference of only 0.1 GtC per year, or 8 percent, and the same as the 2021 estimate. The same paragraph also dates the October fire total to 2020 while using it for the 2022 expectation. The table values themselves are clear; only the description of the change is overstated.",
  "headline": "The 2022 land-use estimate is called much lower, but it is almost unchanged",
  "impact_tier": "minor",
  "claim_ids": ["C1", "C5"],
  "direction": "weakens",
  "anchors": [
    A("Our preliminary estimate of ELUC for 2022 is substantially lower than", "Results Section 3.2.4", "text"),
    A("reaching 1.2 ± 0.7 GtC yr−1 for the 2012–2021 period (Table 6)", "Results Section 3.2.2 and Table 6", "text"),
    A("of around 1.1 GtC in 2022.", "Results Section 3.2.4", "text"),
    A("degradation fires were estimated to be 206 TgC by 14 October 2020.", "Results Section 3.2.4", "text")
  ],
  "math_or_logic_trace": "1.2 - 1.1 = 0.1 GtC/yr. As a fraction of the 1.2 decade average this is 8.3 percent lower, not a substantial drop, and 0.1/0.7 = 0.14 of the stated one-sigma uncertainty. The 2022 value 1.1 also equals the 2021 value 1.1 in Table 5 and Table 6. Separately, the paragraph heading and following sentence concern the 2022 expectation based on fire emissions until 14 October, so the stated 14 October 2020 date is inconsistent with the use made of it.",
  "verification_script": script3,
  "verification_stdout": s3out,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2, ticket3],
  "checks_performed": [
    "Table 5 bookkeeping components (deforestation, organic soils, re/afforestation and wood harvest, other transitions) were summed for every period; differences from the reported net flux are at most 0.1 GtC/yr, covered by the stated rounding to the nearest 0.1.",
    "Table 5 derived rows were recomputed: GCB2022 budget (sink minus bookkeeping emissions), budget constraint (residual sink minus bookkeeping emissions, in which the land-use term cancels), and DGVM net (sink minus DGVM land-use emissions); central values agree within 0.1 GtC/yr in all periods.",
    "Uncertainty propagation was checked in quadrature: the GCB2022 budget uncertainties match sqrt(sink uncertainty^2 + 0.7^2) in every period; the budget-constraint uncertainties match sqrt(fossil^2 + atmospheric growth^2 + ocean^2) once the cancelling land-use term is removed; residual-sink uncertainties match the four-term quadrature within rounding.",
    "DGVM net uncertainties are smaller than the quadrature of the separate sink and land-use spreads, which is consistent with the Table 5 caption definition as the across-model spread of each model's own net flux (implied correlations 0.5 to 0.9); no ticket was opened on this.",
    "Regional land totals for 2012-2021 were summed: north 1.0 +/- 0.4 plus tropics 0.5 +/- 0.3 plus south 0.02 +/- 0.06 equals 1.52 with quadrature 0.50, matching the global DGVM net total 1.5 +/- 0.5; ocean regional totals from the ocean models sum to 2.66 versus the global 2.6, within the stated regional adjustment and rounding.",
    "Gross land-use fluxes were checked: gross emissions minus gross removals gives 1.4 for the 1960s and 1.2 for 2012-2021, matching the net series within 0.1; the top three emitting countries at 0.7 GtC/yr are 58 percent of the reported 1.2 GtC/yr total.",
    "Table 9 and Table A8 were recomputed: bookkeeping emissions plus the non-intact forest sink gives -0.31 and -0.56/-0.57 for the two periods, and the DGVM sink components (non-forest, non-intact forest, intact forest) sum to the reported totals within 0.01; the ticket opened concerns the alternative all-land mapping in Table A8, not this arithmetic.",
    "Cumulative Table 8 land-use uncertainty was checked against its stated rule: 0.7 times 62 years for 1960-2021 equals 43.4, reported as 45 after rounding to the nearest 5, and decadal sums of Table 5 and Table 6 land fluxes reproduce the cumulative totals within rounding.",
    "The climate attribution statement was checked: a 0.63 GtC/yr reduction is 17 percent of the counterfactual sink without the climate effect (3.1 + 0.63 = 3.73), so no ticket was opened on the percentage.",
    "Northern extratropics (north of 30 degrees N) definitions and the inversion versus process-model ranges in Section 3.7.4 were checked for internal consistency; the ranges overlap as described and no arithmetic ticket was opened on the regional split itself.",
    "Table 10 and Table A1 process lists were read against Sections 2.2, 2.5 and Appendix C2/C4; cross-reference slips in Table 10 do not affect any reported flux and no ticket was opened on them."
  ]
}
out = root/"analysis/pkt_85ca69bb62f7_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out)
