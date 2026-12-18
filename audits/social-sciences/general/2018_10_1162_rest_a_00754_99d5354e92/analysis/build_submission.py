import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_0b1cf6c883e0/data/papers/10_1162_rest_a_00754_99d5354e92")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def L(n):  # 1-based line
    return lines[n-1]
def block(a,b):
    return "\n".join(lines[a-1:b])

def script_and_stdout(fname):
    p = root/"analysis"/fname
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True, cwd=str(root/"analysis"))
    return code, out.stdout.rstrip("\n")

s1, o1 = script_and_stdout("check_a6_hours.py")
s2, o2 = script_and_stdout("check_industry_iv.py")
s3, o3 = script_and_stdout("check_a7_panelc.py")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket1 = {
  "violation_type": "statcheck_decision_error",
  "severity": "medium",
  "title": "Country-clustered errors make the IV hours effect significant, contrary to the no-effect summary for Appendix Table A6",
  "headline": "The paper's alternative error calculation makes the drop in total hours statistically significant",
  "impact_tier": "major",
  "claim_ids": ["C2"],
  "direction": "weakens",
  "summary": "Table 4 describes the IV hours estimates (-0.289 and -0.266) as not significant at the 5% level, and the abstract and introduction summarise this as no significant effect on total hours worked. Appendix Table A6 repeats the same IV estimates with standard errors clustered by country (0.118 and 0.123 in columns (5)-(6)). Those give t = -2.45 and t = -2.16; with 17 countries (16 degrees of freedom) the two-sided p-values are 0.026 and 0.046, so both are significant at 5% under the paper's own clustered calculation. The IV standard errors also fall by 30.2% and 20.6%, so the statement that clustered errors 'do not change by much' does not hold for the IV panel and the significance flip for hours is not reported. The hours evidence is therefore sensitive to the error calculation presented in the paper, weakening the unqualified no-effect claim for total hours (Claim C2), although this alone does not overturn the productivity and value-added results.",
  "anchors": [
    anchor(L(619), "Section 4.1 Main results, discussion of Table 4 Panel B columns (5)-(6)", "text"),
    anchor(L(14), "Abstract", "text"),
    anchor(L(1021), "Text introducing Appendix Table A6 (end of Section 4.1)", "text"),
    anchor(block(1817,1823), "Appendix Table A6, Panel B columns (1)-(6)", "table"),
    anchor(block(1811,1816), "Appendix Table A6, Panel B clustered standard errors columns (1)-(6)", "table"),
    anchor(L(1810), "Appendix Table A6 note", "table"),
  ],
  "math_or_logic_trace": "Table 4 Panel B columns (5)-(6), robust errors: -0.289 (0.169), t=-1.71, p~0.087; -0.266 (0.155), t=-1.72, p~0.086, not significant at 5%. Appendix Table A6 Panel B, same coefficients with country-clustered errors: -0.289 (0.118), t=-2.449, p_t16=0.026; -0.266 (0.123), t=-2.163, p_t16=0.046. Both cross the 5% threshold even with only 16 cluster degrees of freedom (17 countries). Standard errors fall 30.2% (0.169->0.118) and 20.6% (0.155->0.123), contradicting 'do not change by much' for the IV panel. OLS hours estimates remain near zero, so the correct reading is that the IV hours result is error-specification sensitive, not a settled zero.",
  "verification_script": s1,
  "verification_stdout": o1,
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "identification_flaw",
  "severity": "high",
  "title": "Replaceability IV varies only across 14 industries, yet inference never clusters at the industry level and cannot absorb industry trends",
  "headline": "The main causal test really compares only 14 industries, yet it counts 238 observations",
  "impact_tier": "major",
  "claim_ids": ["C1", "C2"],
  "direction": "weakens",
  "summary": "The replaceability instrument is defined at the industry level: one value for each of 14 industries, repeated across 17 countries to give 238 country-industry cells. The paper acknowledges that this prevents including industry trends in the 2SLS estimates. Yet Table 4 inference uses robust errors and Appendix Table A6 clusters only by country, never by industry - the level at which the instrument varies and at which industry-wide shocks operate. The paper's own Appendix Table A3 shows industry-wide movements are large: adding industry trends cuts the OLS percentile effect on productivity from 0.572 to 0.352 (-38.5%) and on value added from 0.602 to 0.358 (-40.5%), and cuts the non-parametric top-quartile effects by 54-59% to insignificance (t = 1.39 and 1.60). The IV is purely a between-industry comparison (first-stage F = 152.6 in Appendix Table A5 corresponds to t^2 = 152.4 from 1.321/0.107, treating 238 cells as independent instrument variation), so it cannot absorb those industry trends and its reported precision is unverified at the relevant level. The OLS percentile results with industry trends remain significant, so this does not by itself erase the productivity association, but it weakens the IV part of Claims C1-C2.",
  "anchors": [
    anchor(L(391), "Section 3, construction of the replaceability instrument", "text"),
    anchor(L(166), "Introduction, footnote 5 on the instrument", "footnote"),
    anchor(block(657,658), "Section 4.1, paragraph introducing alternative instruments", "text"),
    anchor(L(111), "Introduction, sample description", "text"),
    anchor(L(1020), "Text introducing Appendix Table A6", "text"),
    anchor(block(1553,1565), "Appendix Table A3 Panel B, percentile OLS without and with industry trends", "table"),
    anchor(block(1540,1552), "Appendix Table A3 Panel A, top-quartile effects without and with industry trends", "table"),
  ],
  "math_or_logic_trace": "Design: 17 countries x 14 industries = 238 cells; instrument index replaceable_i has one value per industry, so at most 14 distinct instrument values repeated 17 times. First stage (Appendix Table A5): 1.321 (0.107), t=12.35, t^2=152.4 vs reported F=152.6, computed from 238 cells. Industry-trend attenuation (Appendix Table A3): percentile OLS Delta ln(VA/H) 0.572 (t=4.85) -> 0.352 (t=2.44), -38.5%; Delta ln(VA) 0.602 (t=4.98) -> 0.358 (t=2.49), -40.5%; non-parametric top quartile Delta ln(VA/H) 0.446 (t=4.09) -> 0.184 (t=1.39), -58.7%; Delta ln(VA) 0.491 (t=4.31) -> 0.225 (t=1.60), -54.2%. Industry-level outcome movements are therefore first-order in the paper's own estimates, while no specification clusters by industry and the IV cannot include industry trends (perfect collinearity, footnote 32 in the paper).",
  "verification_script": s2,
  "verification_stdout": o2,
  "related_flag_ids": []
}

ticket3 = {
  "violation_type": "non_significant_spin",
  "severity": "low",
  "title": "Appendix Table A7 Panel C is described as precisely estimated despite insignificant OLS value-added estimates and a first-stage F of 5.7",
  "headline": "A robustness check described as precise has several estimates that are not statistically clear",
  "impact_tier": "minor",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "summary": "The text introducing Appendix Table A7 panels B and C says the OLS and 2SLS estimates for labour productivity and value added are 'all positive and precisely estimated'. For Panel C (robot services relative to the wage bill) that is not borne out by the table: OLS Delta ln(VA) is 0.120 (0.079), t = 1.52, p approx. 0.13, and 0.127 (0.070), t = 1.81, p approx. 0.07; OLS Delta ln(VA/H) without country trends is 0.133 (0.069), t = 1.93, p approx. 0.054. None reaches the 5% level used elsewhere in the paper for the hours results. The Panel C instrument's first-stage F is 5.7 in every column - which a footnote itself calls 'unfortunately rather weak', well below the conventional threshold of 10 - so the nominal IV t-statistics in that panel cannot be read as precise either. This concerns only the alternative robot-services functional form; the main percentile form in Table 4 and Appendix Table A7 Panels A-B has first-stage F statistics well above 10, so the main productivity conclusion is not overturned by this panel.",
  "anchors": [
    anchor(L(1047), "Section 4.2, discussion of Appendix Table A7 panels B and C", "text"),
    anchor(L(1063), "Footnote 33 to Appendix Table A7 discussion", "footnote"),
    anchor(block(1908,1920), "Appendix Table A7 Panel C1 (OLS), robot services/wage bill coefficients and standard errors", "table"),
    anchor(block(1955,1961), "Appendix Table A7 Panel C2 first-stage F statistics", "table"),
  ],
  "math_or_logic_trace": "Appendix Table A7 Panel C1 OLS: Delta ln(VA) 0.120/0.079 = 1.52 (p~0.13) and 0.127/0.070 = 1.81 (p~0.07); Delta ln(VA/H) col.(1) 0.133/0.069 = 1.93 (p~0.054). All fail at 5%. Panel C2 first-stage F = 5.7 < 10 in all columns, as the paper's own footnote concedes the instrument is weak there. The preceding sentence claiming all Panel B and C OLS and 2SLS productivity/value-added estimates are precisely estimated therefore overstates Panel C.",
  "verification_script": s3,
  "verification_stdout": o3,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2, ticket3],
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed coefficient/standard-error ratios for Tables 3-4 and Appendix Tables A3, A5, A6, A7 and A8; verified Table 3 annualisation (0.446/14 = 3.19 pp per year, exp(0.446/14)-1 = 3.24%) and Table 4 range translation (0.36-0.57 log points over 14 years = 2.6-4.1 pp per year).",
    "Verified the accounting identity coefficient on Delta ln(VA/H) = coefficient on Delta ln(VA) minus coefficient on Delta ln(H) in Table 4 and Appendix Table A3 (e.g. 0.602-0.030=0.572; 0.358-0.006=0.352; 0.607-(-0.266)=0.873), and verified the IV estimate is 1.53 times the OLS estimate with country trends (0.873/0.572), matching 'roughly 50 percent larger'.",
    "Cross-checked the reduced form in Table 5 Panel A divided by the Appendix Table A5 first stage (1.321): 1.153/1.321=0.873, 0.802/1.321=0.607, -0.351/1.321=-0.266, exactly reproducing Table 4 IV column (2)/(4)/(6); verified single-instrument first-stage F statistics approximately equal t-squared (152.4 vs 152.6; 203.2 vs 203.0; 81.6 vs 82.9, consistent with rounding).",
    "Checked Appendix Table A3 industry-trend and Appendix Table A8 depreciation (5%, 10%, 15%) specifications: percentile productivity estimates remain positive and significant there (e.g. Table A8 OLS t = 4.71, 4.85, 3.24), but industry trends attenuate effects by 38-59% (see ticket on the industry-level IV).",
    "Checked summary-table arithmetic in Tables 1-2 and Appendix Table A2: mean robot-density increase 0.898/0.582 = 155% (matching 'more than 150 percent'); quartile raw-change means 3.479 vs 0.130 vs 0.012 give ratios of 26.8 and 10.8, matching the text statements.",
    "Triaged forensics flag flg_5e6514243126 (sample drift 238 to 27): the 27 observations are Table 5 Panel D, country-industries that had not adopted robots by 2007, explicitly described in Section 4.1 as 'comprising only 27 observations'; dismissed as an explained subsample, not unexplained attrition of the main 238 sample.",
    "Recomputed Appendix Table A6 country-clustered t-statistics and p-values for the IV hours columns (ticket 1), Appendix Table A7 Panel C OLS t-statistics and first-stage F (ticket 3), and the 17x14 design counts and Appendix Table A3 attenuation percentages for the industry-level instrument (ticket 2), each in a standalone script embedded in the corresponding ticket.",
    "Inspected Figure 2 notes: panel (a) slope 0.36 (robust SE 0.11) matches Table 4 OLS column (1) 0.359 (0.106), and panel (b) slope 0.029 (0.012) matches Appendix Table A7 raw-density OLS column (1) 0.029 (0.012); no additional arithmetic discrepancy was found in Figures 2-3 descriptions.",
    "Found no replication files in the workspace, so coefficients could not be re-estimated from microdata; all checks above are recomputations from the paper's reported coefficients, standard errors and sample sizes."
  ]
}

out = root/"analysis/pkt_d365a3cdbcd6_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("written", out)
# sanity: anchors verbatim in paper.md
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
for t in submission["new_tickets"]:
    for a in t["anchors"]:
        print(t["title"][:30], a["exact_quote"][:40].replace("\n","|"), a["exact_quote"] in paper)
