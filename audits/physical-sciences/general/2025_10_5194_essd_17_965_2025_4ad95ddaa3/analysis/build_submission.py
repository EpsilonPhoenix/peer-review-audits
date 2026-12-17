import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_b69f279d8f84/data/papers/10_5194_essd_17_965_2025_4ad95ddaa3")
t1_script = (root/"analysis/check_t1.py").read_text(encoding="utf-8")
t2_script = (root/"analysis/check_t2.py").read_text(encoding="utf-8")
t1_out = subprocess.run(["python3", str(root/"analysis/check_t1.py")], capture_output=True, text=True, check=True).stdout.strip()
t2_out = subprocess.run(["python3", str(root/"analysis/check_t2.py")], capture_output=True, text=True, check=True).stdout.strip()

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

ticket1 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Cumulative partitioning percentages in Section 3.9.1 do not match the printed cumulative amounts",
    "headline": "The long-term carbon shares quoted in the closing section do not match the amounts printed alongside them.",
    "impact_tier": "minor",
    "claim_ids": [],
    "direction": "weakens",
    "anchors": [
        anchor("(220 ± 60 GtC; 32 %)", "Section 3.9.1, cumulative 1850-2023 partitioning in the text; Table 8 gives the same 220 GtC land sink and 710 GtC total"),
        anchor("220 ± 60 GtC, 31 % of total anthropogenic emissions", "Section 3.7.1, cumulative land sink since 1850"),
        anchor("amounted to 500 ± 50 GtC", "Section 3.9.1, cumulative 1960-2023 total emissions"),
        anchor("The total emissions were partitioned among the atmosphere (220 ± 5 GtC; 45 %), ocean (130 ± 26 GtC; 25 %),", "Section 3.9.1, cumulative 1960-2023 partitioning"),
        anchor("the nearest 5 GtC, and therefore columns do not necessarily add to zero.", "Table 8 caption, rounding statement"),
    ],
    "summary": (
        "Section 3.9.1 states the percentage shares that go with its own cumulative amounts, but two of those shares are wrong. "
        "For 1850-2023 the amounts are atmosphere 285 GtC, ocean 185 GtC and land 220 GtC out of 710 GtC total emissions, i.e. 40%, 26% and 31%; "
        "the text nevertheless calls the land share 32%, while Section 3.7.1 correctly calls the same 220 GtC '31 % of total anthropogenic emissions'. "
        "Allowing for the stated rounding of Table 8 values to the nearest 5 GtC, the land share can be at most 31.45%, so it cannot round to 32%. "
        "For 1960-2023 the amounts 220, 130 and 150 GtC out of 500 GtC are 44%, 26% and 30%, but the text calls them 45%, 25% and 30%; "
        "the 45% and 25% pair is jointly impossible under nearest-5 rounding (see the trace). The underlying GtC amounts and budget imbalances are unaffected, "
        "so this is a localized reporting error in the descriptive percentages, not an error in the budget totals."
    ),
    "math_or_logic_trace": (
        "1850-2023: 285/710=40.14%, 185/710=26.06%, 220/710=30.99%. With Table 8 amounts rounded to the nearest 5 GtC, "
        "the land amount lies in [217.5,222.5) and the total in [707.5,712.5), so the land share is at most 100*222.5/707.5=31.45%, "
        "below the 31.5% threshold needed to round to 32%. Section 3.7.1's 31% is the consistent value. "
        "1960-2023: 220/500=44.0%, 130/500=26.0%, 150/500=30.0%. For the atmosphere share to round to 45% it must be >=44.5%, "
        "so with the atmosphere amount at most 222.5 GtC the total must be <=222.5/0.445=500.0 GtC. For the ocean share to round to 25% "
        "it must be <25.5%, so with the ocean amount at least 127.5 GtC the total must be >127.5/0.255=500.0 GtC. The two requirements contradict "
        "each other (at a 500 GtC total the shares are exactly 44.5% and 25.5%, rounding to 45% and 26%). A grid search over the nearest-5 ranges "
        "finds no combination giving both 45% and 25%."
    ),
    "verification_script": t1_script,
    "verification_stdout": t1_out,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Combined 2023 sink uncertainty in Section 3.9.1 is understated",
    "headline": "The combined 2023 land and ocean uptake is quoted as more precise than its parts allow.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("(11.1 ± 0.9 GtC yr−1) leads to a BIM of −0.02 GtC, suggesting a near-perfect closure of the global carbon budget.", "Section 3.9.1, 2023 budget closure statement"),
        anchor("GATM was 5.9 ± 0.2 GtC yr−1", "Abstract, 2023 atmospheric growth and its uncertainty"),
        anchor("SOCEAN was 2.9 ± 0.4 GtC yr−1, and SLAND was 2.3 ± 1.0 GtC yr−1, with a near-zero BIM", "Abstract, 2023 ocean and land sinks and their uncertainties"),
        anchor("Uncertainties are similarly propagated in quadrature.", "Figure 9 caption, uncertainty propagation method"),
    ],
    "summary": (
        "Section 3.9.1 adds the 2023 sources and sinks as '11.1 ± 0.9 GtC yr-1' on both sides and calls the resulting budget imbalance of -0.02 GtC yr-1 "
        "a near-perfect closure. The sources side is correct: fossil emissions (10.1 ± 0.5) and land-use emissions (1.0 ± 0.7) combine in quadrature to "
        "sqrt(0.5^2+0.7^2)=0.86, i.e. ±0.9. The sinks side is not: atmospheric growth (±0.2), the ocean sink (±0.4) and the land sink (±1.0) combine to "
        "sqrt(0.2^2+0.4^2+1.0^2)=1.10, i.e. ±1.1, not ±0.9 - the ±0.9 appears to have been copied from the sources side. "
        "Even if every component uncertainty had been rounded down by 0.05, the combined uncertainty would still be 1.02, rounding to 1.0. "
        "The central budget imbalance (-0.02 GtC yr-1) is unchanged and remains near zero, so the closure conclusion survives; only the quoted precision of the combined sinks is overstated."
    ),
    "math_or_logic_trace": (
        "Sources: sqrt(0.5^2 + 0.7^2) = sqrt(0.74) = 0.8602 -> 0.9 (matches the printed sources uncertainty). "
        "Sinks, from the paper's own component uncertainties (GATM 0.2, SOCEAN 0.4, SLAND 1.0 GtC yr-1) combined in quadrature as the paper does elsewhere: "
        "sqrt(0.2^2 + 0.4^2 + 1.0^2) = sqrt(1.20) = 1.0954 -> 1.1, not the printed 0.9. Lower bound allowing each component uncertainty to be rounded down by 0.05: "
        "sqrt(0.15^2+0.35^2+0.95^2)=1.0235 -> 1.0, still not 0.9. Central values are unaffected: 5.9+2.9+2.3=11.1 GtC yr-1."
    ),
    "verification_script": t2_script,
    "verification_stdout": t2_out,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Table 7 period: total emissions (EFOS+ELUC), budget imbalance BIM = EFOS+ELUC-(GATM+SOCEAN+SLAND), residual land sink, and total-emissions uncertainty by quadrature; all match the printed values within the stated rounding to the nearest 0.1 GtC yr-1 (largest deviations 0.1-0.2 GtC yr-1 in the 1990s, covered by the Table 7 rounding note).",
        "Recomputed every Table 8 cumulative period: component sums, sink sums and cumulative BIM for 1750-2023, 1850-2014, 1850-2023, 1960-2023 and 1850-2024; all match within one nearest-5-GtC rounding unit, as the Table 8 caption warns.",
        "Table 5: verified the five bookkeeping components (deforestation, forest regrowth, other transitions, peat, wood harvest) sum exactly to the bookkeeping net flux in all seven periods; verified GCB2024 net land flux (SLAND minus bookkeeping ELUC), DGVM net land flux (SLAND minus DGVM ELUC), the residual sink, and their quadrature uncertainties against Table 7 components - all match within 0.1 GtC yr-1 rounding.",
        "Table 6: verified the GCB2024 ocean sink equals the mean of the GOBM and fCO2-product ensemble means from the 1990s onward (e.g. 2014-2023: (2.6+3.1)/2=2.85 -> 2.9) and is consistent with the stated half-offset method before 1990.",
        "Cross-checked Table 5 + Table 6 method sums for 2014-2023: inversions 3.1+1.4=4.5, atmospheric O2 3.4+1.0=4.4-4.5, ESMs 2.5+2.2=4.7 GtC yr-1, matching Section 3.8.1; regional (north/tropics/south) ocean and land components sum to the global values within rounding.",
        "Checked unit conversions with the Table 1 factor 2.124 GtC ppm-1: 2.79 ppm -> 5.93 GtC, 2.87 ppm -> 6.10 GtC, 419.31 ppm -> 891 GtC atmospheric burden, and cumulative 1850-2023 atmospheric growth 285 GtC from the 285.1 to 419.31 ppm rise - all consistent.",
        "Checked airborne/ocean/land fractions for 2014-2023 (5.2/10.8=48.1%, 2.9/10.8=26.9%, 3.2/10.8=29.6%, BIM -3.7%): the printed 48/26/30/~4% are jointly attainable from unrounded values inside the 0.1 GtC rounding bins, so no ticket was opened for the headline decade fractions.",
        "Checked the 2023 central budget: rounded components give BIM 0.0 (Table 7 prints 0) and the text value -0.02 GtC yr-1 is consistent with unrounded components under the stated rounding.",
        "Checked GATM decadal uncertainties: post-1980 0.02 GtC yr-1 and pre-1980 0.07 GtC yr-1 follow the stated scaling 0.02 x (0.61/0.17) = 0.07; the 2024 annual-mean concentration (422.45 ppm) was not compared naively with the 2023 mean plus the Dec-Jan growth rate, because Section 2.4 defines annual growth from December-January pairs, not from annual-mean differences.",
        "Checked derived percentages in Sections 3.6-3.7: climate effect on the ocean sink 0.17/2.9=5.9%, on the land sink 0.87/3.2=27%, 2023 land-sink drop (3.9-2.3)/3.9=41%, river-flux bands 0.14+0.42+0.09=0.65 GtC yr-1 - all match.",
        "Triaged all five forensics flags (table_13 / paper Table 9): dismissed as parser artifacts - those columns are average annual fossil-emission growth rates (% yr-1) for 2004-2013 and 2014-2023, not percentage shares that should sum to 100%; this table is also outside the sinks scope.",
        "Opened tickets only where errors survive interval checks under the paper's own stated rounding (nearest 0.1 GtC yr-1 for Table 7, nearest 5 GtC for Table 8): the Section 3.9.1 cumulative percentage shares and the Section 3.9.1 combined 2023 sink uncertainty.",
    ],
}

out = root/"analysis/pkt_e87b15084a61_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
# sanity: anchors must be substrings of paper.md (single-line check)
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
for t in submission["new_tickets"]:
    for a in t["anchors"]:
        print(t["title"][:30], a["exact_quote"][:60], a["exact_quote"] in paper)
