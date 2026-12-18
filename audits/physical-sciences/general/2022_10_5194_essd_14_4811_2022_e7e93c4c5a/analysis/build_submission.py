import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_b57311435354/data/papers/10_5194_essd_14_4811_2022_e7e93c4c5a")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def line(n):
    # n is 1-based as shown in read output
    return lines[n-1].rstrip("\n")

# sanity print anchors
for n in [259,260,1859,1860,4883,4885,4886,4887,7631]:
    print(n, repr(line(n)))

script1 = (root/"analysis/verify_trend_factor3.py").read_text(encoding="utf-8")
script2 = (root/"analysis/verify_mpi_coverage.py").read_text(encoding="utf-8")
out1 = subprocess.check_output(["python3", str(root/"analysis/verify_trend_factor3.py")], text=True)
out2 = subprocess.check_output(["python3", str(root/"analysis/verify_mpi_coverage.py")], text=True)
print(out1)
print(out2)

ticket1 = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "Factor-of-three ocean-sink trend gap since 2010 is not statistically distinguishable",
    "headline": "The headline threefold difference in how fast the ocean sink is growing is well within the reported uncertainty, so the two methods may not actually disagree on the trend.",
    "impact_tier": "major",
    "claim_ids": ["C2", "C5"],
    "direction": "weakens",
    "summary": "The Executive Summary presents the growth of the ocean sink in the past decade as having an uncertainty of a factor of 3, with data-product and model trends since 2010 of about +0.7 and +0.2 GtC per year per decade. The Results give the unrounded trends as +0.66 ± 0.38 for data products and +0.21 ± 0.14 for models (central trend +0.44). The difference is 0.45, but its standard error is about 0.41, so the difference is only about 1.1 standard errors (two-sided p about 0.27) and the 95% intervals, [-0.08, 1.40] and [-0.06, 0.48], overlap broadly and both include zero. A ratio of two such small, uncertain trends is unstable, and the rounded Executive Summary numbers (0.7/0.2) even imply a ratio of 3.5 rather than the unrounded 3.14. Presenting the factor of 3 in the summary and abstract-level claim C5 without these uncertainties overstates the evidence for a trend discrepancy since 2010. This does not overturn the decadal mean ocean sink of 2.9 ± 0.4 GtC per year in C2, which is a separate level estimate, but it weakens the specific claim that the growth rate since 2010 is discrepant by a factor of three.",
    "anchors": [
        {"exact_quote": line(259), "location": "Executive summary, ocean CO2 sink paragraph", "source_kind": "text"},
        {"exact_quote": line(260), "location": "Executive summary, ocean CO2 sink paragraph", "source_kind": "text"},
        {"exact_quote": line(1859), "location": "Results Section 3.5.2, ocean sink trend since 2010", "source_kind": "text"},
        {"exact_quote": line(1860), "location": "Results Section 3.5.2, ocean sink trend since 2010", "source_kind": "text"},
    ],
    "math_or_logic_trace": "Treating the reported ± values as 1-sigma, as the paper does for Table 6 uncertainties: since-2010 difference = 0.66 - 0.21 = 0.45 GtC/yr per decade. SE(difference) = sqrt(0.38^2 + 0.14^2) = sqrt(0.1444 + 0.0196) = sqrt(0.1640) = 0.405. z = 0.45/0.405 = 1.11, two-sided normal p = 0.266. Model 95% interval = 0.21 ± 1.96*0.14 = [-0.06, 0.48]; data-product 95% interval = 0.66 ± 1.96*0.38 = [-0.08, 1.40]; intervals overlap on [ -0.06, 0.48 ] and both include zero. Ratio of unrounded point estimates = 0.66/0.21 = 3.14; ratio of rounded Executive Summary values = 0.7/0.2 = 3.50. Averaging the two trends gives (0.21+0.66)/2 = 0.435, matching the reported central 0.44, with propagated SE = 0.405/2 = 0.202, an uncertainty the summary does not report. For comparison, since 2002 the difference is 0.61-0.28 = 0.33 with SE sqrt(0.17^2+0.07^2)=0.184, z=1.79, p=0.073, so even the longer window is only borderline. The paper reports a descriptive difference in ensemble means, but the Executive Summary/abstract framing as a factor-of-three uncertainty is not supported as a statistically distinguishable discrepancy since 2010.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "low",
    "title": "One ocean product is described as both filled to full coverage and still needing scaling",
    "headline": "The method description puts the same ocean dataset on both sides of a coverage rule, so a reader cannot tell whether its numbers were scaled up or not.",
    "impact_tier": "minor",
    "claim_ids": ["C2", "C5"],
    "direction": "weakens",
    "summary": "Appendix C3.1 first places MPI-SOMFFN among the three products filled by the data provider, using the Landschützer et al. (2020) methodology. The next sentence then places MPI-SOMFFN among the products that remained below 99% coverage of the ice-free ocean and were scaled regionally. Table 4 adds a third description, saying the MPI-SOMFFN estimate now covers the full ocean domain. Counting the three lists in Appendix C3.1 gives 2 + 3 + 4 = 9 category slots for only 8 distinct products, with MPI-SOMFFN the sole overlap between the filled group and the remained-below-99%-and-scaled group. A reader therefore cannot tell from the paper whether MPI-SOMFFN, one of the seven products in the data-product mean, was left as filled by its provider or was additionally scaled region by region. This is a localized reporting inconsistency in the product description underpinning the data-product mean and trend; on its own it does not prove the published mean or trend values are wrong.",
    "anchors": [
        {"exact_quote": line(4883), "location": "Appendix C3.1, coverage and scaling paragraph", "source_kind": "appendix"},
        {"exact_quote": line(4885), "location": "Appendix C3.1, coverage and scaling paragraph", "source_kind": "appendix"},
        {"exact_quote": line(4886), "location": "Appendix C3.1, coverage and scaling paragraph", "source_kind": "appendix"},
        {"exact_quote": line(4887), "location": "Appendix C3.1, coverage and scaling paragraph", "source_kind": "appendix"},
        {"exact_quote": line(7631), "location": "Table 4, MPI-SOMFFN row", "source_kind": "table"},
    ],
    "math_or_logic_trace": "Hardcoded lists from Appendix C3.1: at-or-above-99% = {Jena-MLS, OS-ETHZ-GRaCER} (2); filled by provider = {JMA-MLR, LDEO-HPD, MPI-SOMFFN} (3); remained below 99% and scaled = {CMEMS-LSCE-FFNN, MPI-SOMFFN, NIES-NN, UOx-Watson} (4). Total slots = 2+3+4 = 9. Distinct products across the lists = 8. Intersection of filled-by-provider and remained-below-99% = {MPI-SOMFFN}. Table 4 states this same product now covers the full ocean domain. The three descriptions cannot all be applied literally at once without stating an extra step (for example, filled partially and then scaled), which the text does not state.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Table 6 budget imbalance for every period (1960s to 2022) from EFOS+ELUC-(GATM+SOCEAN+SLAND): all recomputed values match the reported BIM within 0.1 GtC per year, consistent with the caption statement that values are rounded to the nearest 0.1 and columns do not necessarily add to zero; no ocean-sink arithmetic error found there.",
        "Recomputed 2012-2021 partitioning percentages from Table 6 rounded values: GATM 5.2/10.8 = 48.1%, SLAND 3.1/10.8 = 28.7%, SOCEAN 2.9/10.8 = 26.9%, compared with reported 48%, 29% and 26%; the SOCEAN value is within the range obtainable from unrounded inputs rounding to the Table 6 values, so this was not opened as a flaw.",
        "Recomputed central SOCEAN trends as the average of the model and data-product trends: since 2002 (0.28+0.61)/2 = 0.445 versus reported 0.45, and since 2010 (0.21+0.66)/2 = 0.435 versus reported 0.44; both match within rounding (see Ticket 1 for the significance of the difference).",
        "Tested the since-2002 trend difference as well as since-2010: since 2002 difference 0.33, SE 0.184, z = 1.79, p = 0.073, 95% intervals [0.14, 0.42] and [0.28, 0.94] overlap; recorded as part of Ticket 1 rather than a separate ticket.",
        "Recomputed decadal-mean ocean-sink differences for 2012-2021: global GOBMs 2.6 ± 0.5 versus data products 3.2 ± 0.6 (difference 0.6, average 2.9, matching Table 6), north of 30N 1.2 versus 1.4, tropics 0.06 versus 0.00, south of 30S 1.4 versus 1.8; regional sums are 2.66 (models) and 3.20 (data products) from text values rounded to one decimal, and 2.93 for the averaged central estimate versus global 2.9 (difference 0.03, within the Figure 13 caption bound of 0.05); no material regional-sum error found.",
        "Recomputed the ocean uncertainty quadrature in Appendix C3.3 from the listed components: models sqrt(0.3^2+0.4^2) = 0.50, data products sqrt(0.3^2+0.2^2+0.2^2+0.1^2+0.3^2+0.2^2) = 0.56, reported as ±0.6, and central sqrt((0.5/2)^2+(0.6/2)^2) = 0.39, reported as ±0.4; the propagation from the listed (rounded) components reproduces the published values.",
        "Checked the river-flux adjustment distribution in Section 2.4: north 0.17 + tropics 0.16 + south 0.32 = 0.65 GtC per year, matching the global river adjustment of 0.65 GtC per year subtracted from fCO2-based products; the paper explicitly acknowledges the latitudinal-boundary and regional-distribution uncertainty (Aumont et al. 2001 versus Lacroix et al. 2020), so this was treated as a disclosed uncertainty, not a hidden arithmetic flaw.",
        "Checked cumulative ocean-sink statements against Table 8: 20% of 175 GtC (1850-2021) = 35 GtC, matching 175 ± 35; 120 GtC since 1960 is 68.6% of 175 GtC, matching the statement that more than two-thirds was taken up since 1960; 175/670 = 26.1% of cumulative emissions, matching the stated 26%.",
        "Checked ensemble composition counts: 10 ocean models (7 showing a decrease plus 3 showing an increase in 2021 in Section 3.5.3) and 7 data products in the ensemble mean plus the Watson et al. product shown but excluded (8 shown in total), consistent with Appendix C3.1 and the Figure 10 caption; the 2021 tally of 6 decreases plus 2 increases among data products counts the 8 shown products, so it was not opened as a separate flaw.",
        "Cross-checked Table 10 ocean uncertainty sources (sparse fCO2 observations, riverine outgassing, underestimated interior storage, near-surface temperature and salinity gradients) against Sections 3.5.2, 3.5.5 and 3.8.2 and Appendix C3; the skin-effect sensitivity (up to 0.9 GtC per year in Watson et al. 2020, 0.6 in Dong et al. 2022, and the resulting data-product-only values of 3.8 to more than 4 GtC per year) is explicitly discussed and the exclusion of Watson et al. from the ensemble mean is justified in the text, so no undisclosed exclusion was found.",
        "Inspected Table A3 product descriptions and Table A5 (SOCATv2022 attribution for 2021): Table A5 lists individual platforms and regions without a published total that could be falsified by summation in this audit, and no Southern Hemisphere total is claimed from A5 in the text; no arithmetic flaw was verified from A5.",
        "Triaged the deterministic forensics flags for this paper (none reported) and confirmed by the independent recomputations above that no additional table-arithmetic, percentage, cumulative-total or uncertainty-propagation error in the ocean-sink scope (Tables 6 and 10, Tables A3 and A5, Sections 2.4, 3.5, 3.7 and Appendix C3) rises to a substantive flaw beyond the two tickets proposed.",
    ],
}

out_path = root/"analysis/pkt_3c3a68a4fc91_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out_path)
