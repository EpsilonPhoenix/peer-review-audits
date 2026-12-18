import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_03499bbc4b61/data/papers/10_5194_essd_14_1917_2022_ee5300ea48")
paper_text = (root / "parsed/paper.md").read_text(encoding="utf-8")

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"script failed: {p.stderr}\n{script}")
    return p.stdout.rstrip("\n")

script1 = """import sympy as sp
S0, S1, S2 = sp.symbols('S0 S1 S2')
co2_paper = S1 - S0
climate_paper = S2 - S1 - S0
climate_correct = S2 - S1
total = S2 - S0
print('paper CO2 + paper climate - total =', sp.simplify(co2_paper + climate_paper - total))
print('correct climate - paper climate =', sp.simplify(climate_correct - climate_paper))
# Illustrative non-zero control, using paper SLAND total 3.1 and climate effect -0.45 (Sect. 3.6.2)
S0v = 0.20
total_v = 3.1
climate_correct_v = -0.45
S2v = S0v + total_v
S1v = S2v - climate_correct_v
co2v = S1v - S0v
climate_paperv = S2v - S1v - S0v
print(f'illustrative S0={S0v:.2f}, S1={S1v:.2f}, S2={S2v:.2f}')
print(f'CO2 effect = {co2v:.2f}; correct climate = {climate_correct_v:.2f}; sum = {co2v + climate_correct_v:.2f}')
print(f'paper climate formula = {climate_paperv:.2f}; paper sum = {co2v + climate_paperv:.2f}; total = {total_v:.2f}')
"""

script2 = """from collections import Counter
# Table A4 transport models for the six inversions, in table order:
# CarbonTracker Europe, Jena CarboScope, Copernicus Atmosphere, UoE, CMS-Flux, NISMON-CO2
models = ["TM5", "TM3", "LMDZ v6", "GEOS-CHEM", "GEOS-CHEM", "NICAM-TM"]
c = Counter(models)
print(f"systems: {len(models)}")
print(f"distinct transport models: {len(c)}")
print("duplicated:", {k: v for k, v in c.items() if v > 1})
"""

script3 = """import math
# Table 6, 2011-2020 inputs to EFOS - GATM - SOCEAN (GtC yr-1)
efos, efos_sig = 9.5, 0.5
gatm, gatm_sig = 5.1, 0.02
socean, socean_sig = 2.8, 0.4
value = efos - gatm - socean
sigma = math.sqrt(efos_sig**2 + gatm_sig**2 + socean_sig**2)
print(f"value from rounded Table 6 inputs: {value:.2f} (Table 5 reports 1.7 from unrounded inputs)")
print(f"combined sigma: {sigma:.3f} -> rounds to {round(sigma, 1):.1f}")
print("Table 5 budget-constraint sigma for 2011-2020: 0.6")
print("Section 3.7.2 text sigma for same quantity: 0.8")
print(f"difference text - quadrature: {0.8 - sigma:.3f}")
"""

script4 = """# Same decadal land-sink value labelled with two different periods in the paper
text_3_6_2 = ("2010-2019", 3.1, 0.6)   # Section 3.6.2
table_6 = ("2011-2020", 3.1, 0.6)     # Table 6, Terrestrial sink (SLAND), 2011-2020 column
print(f"Section 3.6.2: {text_3_6_2[0]} = {text_3_6_2[1]} +/- {text_3_6_2[2]} GtC yr-1")
print(f"Table 6:       {table_6[0]} = {table_6[1]} +/- {table_6[2]} GtC yr-1")
print(f"start-year difference: {2011 - 2010} year; end-year difference: {2020 - 2019} year")
print(f"value and uncertainty identical: {text_3_6_2[1:] == table_6[1:]}")
"""

script5 = """import math
# 2020 land sink: DGVM ensemble vs budget-residual estimate (GtC yr-1), Table 5 / Section 3.6.3
dgvm, dgvm_sig = 2.9, 1.0
resid, resid_sig = 2.1, 0.9
diff = dgvm - resid
combined = math.sqrt(dgvm_sig**2 + resid_sig**2)
z = diff / combined
p_two_sided = math.erfc(z / math.sqrt(2))
lo = max(dgvm - dgvm_sig, resid - resid_sig)
hi = min(dgvm + dgvm_sig, resid + resid_sig)
print(f"difference: {diff:.2f} GtC yr-1")
print(f"combined sigma (independent estimates): {combined:.3f}")
print(f"z = {z:.2f}, two-sided p = {p_two_sided:.3f}")
print(f"1-sigma intervals: DGVM [{dgvm - dgvm_sig:.1f}, {dgvm + dgvm_sig:.1f}], residual [{resid - resid_sig:.1f}, {resid + resid_sig:.1f}], overlap [{lo:.1f}, {hi:.1f}]")
"""

scripts = [script1, script2, script3, script4, script5]
stdouts = [run(s) for s in scripts]
for s, o in zip(scripts, stdouts):
    assert "open(" not in s and "read_text" not in s and "parsed/" not in s
    print("---STDOUT---")
    print(o)

def anchor(quote, location, kind):
    assert quote in paper_text, f"anchor not found: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Climate-effect formula for the land sink subtracts the control twice",
        "headline": "The formula for the climate contribution to the land sink subtracts an extra control term, so the parts do not add up to the total.",
        "summary": "Appendix C4 defines a control run (S0), a run with rising carbon dioxide and nitrogen only (S1), and a run with carbon dioxide, nitrogen and climate change (S2). The climate contribution is the extra change in S2 beyond S1, namely S2 minus S1. The appendix instead prints the climate contribution as S2 minus S1 minus S0. With the printed carbon-dioxide term (S1 minus S0), the two parts sum to S2 minus twice S0, not to the total land-sink anomaly S2 minus S0. The total land sink itself, taken from S2, is not changed by this, but the split between carbon-dioxide fertilisation and climate shown for the land sink is misstated as written, including the Section 3.6.2 statement that climate reduces the sink by about 0.45 GtC per year. The paper requires only a steady control after spin-up, not a control flux of exactly zero, so the extra term cannot be dropped as an identity.",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C5"],
        "direction": "weakens",
        "anchors": [
            anchor("further separate SLAND into contributions from CO2 (= S1 −", "Appendix C4, DGVM simulations", "appendix"),
            anchor("S0) and climate (= S2 −S1 −S0).", "Appendix C4, DGVM simulations", "appendix"),
            anchor("(S1) differs from S0 by applying historical changes in atmospheric CO2 concentration and N inputs. Simulation 2 (S2)", "Appendix C4, DGVM simulations", "appendix"),
            anchor("S2 is used to estimate the land sink component of the", "Appendix C4, DGVM simulations", "appendix"),
        ],
        "math_or_logic_trace": "Let total anomaly T = S2 - S0. Printed CO2 term = S1 - S0. Printed climate term = S2 - S1 - S0. Printed sum = S2 - 2*S0 = T - S0, so it falls short of the total by exactly S0. The correct climate increment is S2 - S1, and correct climate minus printed climate = S0. The script verifies this symbolically and illustrates it with a non-zero control (S0 = 0.20) together with the paper totals (land sink 3.1 GtC/yr and climate effect -0.45 GtC/yr from Section 3.6.2): correct parts 3.55 and -0.45 sum to 3.10, printed parts sum to 2.90.",
        "verification_script": script1,
        "verification_stdout": stdouts[0],
        "related_flag_ids": [],
    },
    {
        "violation_type": "code_table_mismatch",
        "severity": "low",
        "title": "Two inversions share one transport model although the text says each uses a different one",
        "headline": "Two of the six atmospheric inversions use the same transport model, even though the text says each system uses a different one.",
        "summary": "Appendix C5 states that each inversion system uses a different transport model, and notes that the transport model drives differences in the latitudinal flux split. Table A4 lists six systems but only five distinct transport models: the UoE system and CMS-Flux are both listed as GEOS-CHEM. The six-way spread used for the north, tropics and south comparisons therefore contains one duplicated transport choice, so those two systems are less independent in transport than the text implies. The paper elsewhere notes shared prior fluxes and reports the inversion range rather than a mean, so the headline budget values are unchanged; this is a localized misstatement about independence.",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            anchor("Each system uses a different transport model, which was demonstrated to be a driving factor", "Appendix C5, Methodology atmospheric inversions", "appendix"),
            anchor("|  | CarbonTracker | Jena CarboScope | Copernicus | UoE | CMS-Flux | NISMON-CO2 |", "Table A4, inversion setups", "table"),
            anchor("| Transport model | TM5 | TM3 | LMDZ v6 | GEOS-CHEM | GEOS-CHEM | NICAM-TM |", "Table A4, inversion setups", "table"),
        ],
        "math_or_logic_trace": "Table A4 transport-model row, in column order CarbonTracker Europe, Jena CarboScope, Copernicus Atmosphere, UoE, CMS-Flux, NISMON-CO2, is TM5, TM3, LMDZ v6, GEOS-CHEM, GEOS-CHEM, NICAM-TM. That is 5 distinct models for 6 systems, with GEOS-CHEM appearing twice, contradicting the Appendix C5 statement that each system uses a different transport model. The script counts the hardcoded Table A4 entries directly.",
        "verification_script": script2,
        "verification_stdout": stdouts[1],
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Text and Table 5 disagree on the uncertainty of the budget-constraint land flux",
        "headline": "The text gives a larger uncertainty for the budget-check land flux than the table it cites for the same number.",
        "summary": "In Section 3.7.2 the budget constraint for total atmosphere-to-land flux over 2011-2020 is quoted as 1.7 plus or minus 0.8 GtC per year, citing Table 5. Table 5 itself gives the same budget-constraint quantity as 1.7 plus or minus 0.6 GtC per year. Combining the Table 6 uncertainties for fossil emissions (9.5 plus or minus 0.5), atmospheric growth (5.1 plus or minus 0.02) and the ocean sink (2.8 plus or minus 0.4) in quadrature gives 0.64, which rounds to the table value 0.6, not 0.8. The central value and the conclusion that the estimates agree are unchanged, and the text value is the more conservative one, so this is a localized reporting inconsistency.",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "neutral",
        "anchors": [
            anchor("constraint (EFOS −GATM −SOCEAN, 1.7 ± 0.8 GtC yr−1 Table 5)", "Section 3.7.2, Total atmosphere-to-land fluxes", "text"),
            anchor("| Budget constraint (2a-1a) | 0.2 ± 0.4 | 0.6 ± 0.5 | 0.3 ± 0.5 1.2 ± 0.5 | 1.5 ± 0.6 | 1.7 ± 0.6 | 1.3 ± 0.6 |", "Table 5, Budget constraint row, 2011-2020 column", "table"),
            anchor("Fossil CO2 emissions (EFOS)∗ | 3.0 ± 0.2 | 4.7 ± 0.2 | 5.5 ± 0.3 | 6.3 ± 0.3 7.7 ± 0.4 | 9.5 ± 0.5 | 9.3 ± 0.5 | 9.9 ± 0.5 |", "Table 6, Fossil CO2 emissions row, 2011-2020 column", "table"),
            anchor("| Growth rate in atmospheric CO2 (GATM) | 1.7 ± 0.07 | 2.8 ± 0.07 | 3.4 ± 0.02 | 3.1 ± 0.02 4.0 ± 0.02 | 5.1 ± 0.02 | 5.0 ± 0.2 | 5.3 ± 0.1 |", "Table 6, Atmospheric growth row, 2011-2020 column", "table"),
            anchor("| Ocean sink (SOCEAN) | 1.1 ± 0.4 | 1.3 ± 0.4 | 1.8 ± 0.4 | 2.0 ± 0.4 2.2 ± 0.4 | 2.8 ± 0.4 | 3.0 ± 0.4 | 2.9 ± 0.4 |", "Table 6, Ocean sink row, 2011-2020 column", "table"),
        ],
        "math_or_logic_trace": "Budget constraint = EFOS - GATM - SOCEAN for 2011-2020. From Table 6: 9.5 - 5.1 - 2.8 = 1.6 from rounded inputs (Table 5 reports 1.7 from unrounded inputs, consistent within rounding). Uncertainty by quadrature: sqrt(0.5^2 + 0.02^2 + 0.4^2) = sqrt(0.4104) = 0.641, rounding to 0.6 as in Table 5. The Section 3.7.2 text value 0.8 is 0.159 above the quadrature result and does not match the cited table.",
        "verification_script": script3,
        "verification_stdout": stdouts[2],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Wrong decade label for the 3.1 GtC per year land sink in Section 3.6.2",
        "headline": "One decade is labelled with the wrong years for the land-sink average.",
        "summary": "Section 3.6.2 describes the land sink rising to 3.1 plus or minus 0.6 GtC per year during 2010-2019. The same value, 3.1 plus or minus 0.6, is labelled 2011-2020 in Table 6, in Table 5, and in the executive summary sentence giving the land sink during the 2011-2020 decade. The number itself matches the 2011-2020 table column, so the value is right and only the period label in Section 3.6.2 (repeated in the next sentence) is shifted by one year. Readers comparing the text with the tables are given two different periods for one decadal mean.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "neutral",
        "anchors": [
            anchor("in the 1960s to 3.1 ± 0.6 GtC yr−1 during 2010–2019, with", "Section 3.6.2, Recent period 1960-2020", "text"),
            anchor("sink was 3.1 ± 0.6 GtC yr−1 during the 2011–2020 decade", "Executive summary, land CO2 sink paragraph", "text"),
            anchor("| Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |", "Table 6, Terrestrial sink row, 2011-2020 column", "table"),
        ],
        "math_or_logic_trace": "Section 3.6.2 assigns (3.1, 0.6) to 2010-2019. Table 6 and the executive summary assign the identical (3.1, 0.6) to 2011-2020. Start years differ by 1 (2011-2010) and end years differ by 1 (2020-2019), while value and uncertainty are identical. The script prints both assignments from the hardcoded paper values.",
        "verification_script": script4,
        "verification_stdout": stdouts[3],
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "low",
        "title": "2020 land-sink difference described as significant despite overlapping uncertainties",
        "headline": "The 2020 land-sink gap is called significant, but the two estimates overlap widely.",
        "summary": "Section 3.6.3 calls the 2020 vegetation-model land sink of 2.9 plus or minus 1.0 GtC per year significantly larger than the budget-residual estimate of 2.1 plus or minus 0.9 GtC per year. The difference is 0.8 GtC per year, smaller than either uncertainty alone and much smaller than their combined uncertainty of about 1.35 GtC per year for two independent estimates. The one-standard-deviation ranges overlap from 1.9 to 3.0 GtC per year. So the 2020 gap is well within the stated uncertainties, as the appendix itself notes for residual versus model estimates in general, and describing it as significant overstates the disagreement for that single year. The headline 2020 land-sink estimate is unchanged.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "anchors": [
            anchor("The terrestrial CO2 sink from the DGVM ensemble was", "Section 3.6.3, Final year 2020", "text"),
            anchor("DGVM estimate for 2020 is significantly larger than the", "Section 3.6.3, Final year 2020", "text"),
            anchor("2.1 ± 0.9 GtC yr−1 estimate from the residual sink from the", "Section 3.6.3, Final year 2020", "text"),
            anchor("| Residual sink from global budget (EFOS + ELUC− | 1.8 ± 0.8 | 1.9 ± 0.8 | 1.6 ± 0.9 2.5 ± 0.9 | 2.7 ± 0.9 | 2.8 ± 0.9 | 2.1 ± 0.9 |", "Table 5, Residual sink row, 2020 column", "table"),
            anchor("| Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |", "Table 6, Terrestrial sink row, 2020 column", "table"),
        ],
        "math_or_logic_trace": "Difference = 2.9 - 2.1 = 0.8. Combined sigma for independent estimates = sqrt(1.0^2 + 0.9^2) = 1.345. z = 0.8 / 1.345 = 0.59, two-sided p = 0.552. One-sigma intervals are [1.9, 3.9] and [1.2, 3.0], overlapping over [1.9, 3.0]. A sub-one-sigma difference is not statistically significant at any conventional level. The script recomputes all of these from the hardcoded Table 5 and Table 6 values.",
        "verification_script": script5,
        "verification_stdout": stdouts[4],
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every derived row of Table 5 (bookkeeping source plus sink versus net, GCB budget total land flux, budget constraint, and vegetation-model net flux) for all decades and 2020; differences from the printed rounded values are within the stated 0.1 GtC rounding, except for the Section 3.7.2 uncertainty mismatch reported as a ticket.",
        "Recomputed the Table 6 budget imbalance for every period including the 2021 projection from fossil emissions, land-use emissions, atmospheric growth, ocean sink and land sink; all values match within 0.1 GtC rounding.",
        "Recomputed the 2011-2020 quadrature uncertainties for the residual land sink and the budget constraint from Table 6 inputs; the residual land-sink uncertainty matches Table 5 within rounding, and the budget-constraint quadrature matches Table 5 (0.6) rather than the Section 3.7.2 text (0.8).",
        "Checked regional partitioning arithmetic in Section 3.7.4: north, tropics and south process-model totals sum to the global vegetation-model plus ocean-model total (4.1 GtC/yr), regional ocean components sum to the global ocean-model value, and the vegetation-model north-minus-south land difference is consistent with the reported 0.5 plus or minus 0.5 GtC/yr within rounding of the regional components.",
        "Counted the vegetation models listed for the land sink in Table 4 (17 names, matching Sections 2.5 and Appendix C4) and the atmospheric inversions in Table 4 and Table A4 (6 systems, matching Section 2.6); Table 5 inversion counts by decade are consistent with the Table A4 coverage periods requiring full-decade coverage.",
        "Checked the simulation definitions in Appendix C4 (control, carbon-dioxide-plus-nitrogen, plus climate, plus land-use change) against the ocean attribution analogy and against the Figure 10 and Section 3.6.2 climate-effect statement; this exposed the extra control-term subtraction reported as a ticket.",
        "Checked Table A4 transport models, resolutions and forcing against the Appendix C5 statement that each system uses a different transport model; this exposed the duplicated GEOS-CHEM entry reported as a ticket.",
        "Checked decade labels and values for the land sink across the executive summary, Sections 3.6 and 3.7, Table 5 and Table 6; this exposed the 2010-2019 label for the 2011-2020 value reported as a ticket, and confirmed other labels (including the 0.5 GtC/yr increase over the 2000s value of 2.6) are consistent.",
        "Tested the Section 3.6.3 wording significantly larger for 2020 against the Table 5 uncertainties (difference 0.8 GtC/yr, combined sigma 1.35 GtC/yr, z = 0.59); this exposed the non-significant-spin ticket.",
        "Triaged the deterministic forensics file (no flags reported) and confirmed there are no replication files in the workspace, so all checks were performed from the paper text and tables with standalone recomputation scripts.",
    ],
}

out = root / "analysis/pkt_9292d4c4432c_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
