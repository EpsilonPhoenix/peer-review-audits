import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_701e6f71a6c8/data/papers/10_1111_jofi_12505_f61a022444")

def run(name):
    p = root / "analysis" / name
    script = p.read_text()
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True)
    return script, out.stdout.rstrip("\n")

s_stars, o_stars = run("verify_pkt_e290_stars.py")
s_diff, o_diff = run("verify_pkt_e290_diffs.py")
s_trust, o_trust = run("verify_pkt_e290_trust.py")
s_time, o_time = run("verify_pkt_e290_timing.py")

def anchor(quote, location, kind="table"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Regional-trust difference described as substantial despite a non-significant abnormal-return test",
        "headline": "High-trust regions do not show a clear extra CSR payoff in abnormal returns",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            anchor("depending on whether the firm is headquartered in a high- or low-trust region. The results indicate that crisisperiod returns are more affected by CSR in high-trust regions compared to low-trust regions. For raw returns,", "Section III.E Regional trust and the relation between CSR and returns", "text"),
            anchor("level. For abnormal returns, there is also a substantial difference between the two sets of regions although it is of", "Section III.E Regional trust and the relation between CSR and returns", "text"),
            anchor("| CSR * Crisis * (High – Low Trust) | 0.0121 | 0.0041 |", "Table IV Panel C"),
            anchor("| (p-value) | (0.06) | (0.64) |", "Table IV Panel C"),
        ],
        "math_or_logic_trace": "High-minus-low crisis difference: raw 0.0275-0.0154=0.0121 with reported p=0.06 (significant only at the 10% level, not at 5%); abnormal 0.0171-0.0130=0.0041 with reported p=0.64 (distinguishable from zero at neither 5% nor 10%). The abnormal point difference times one standard deviation of CSR (0.381) is only 0.0041*0.381=0.0016, about 0.16 percentage points per month, and its test is decisively non-significant. That both regional coefficients are individually significant does not test whether they differ from each other; the direct difference test in the table is the relevant evidence, and it is marginal for raw returns and null for abnormal returns.",
        "verification_script": s_trust,
        "verification_stdout": o_trust,
        "related_flag_ids": [],
    },
    {
        "violation_type": "statcheck_decision_error",
        "severity": "medium",
        "title": "Post-crisis internal and external CSR coefficients carry unjustified significance stars",
        "headline": "Two after-crisis results carry stronger significance stars than their numbers justify",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            anchor("| Int. Stakeholder CSR * Post-crisis | 0.0002 | 0.0049** |", "Table IV Panel D"),
            anchor("|  | (0.0027) | (0.0029) |", "Table IV Panel D"),
            anchor("| Ext. Stakeholder CSR * Post-crisis | 0.0057* | -0.0048 |", "Table IV Panel D"),
            anchor("|  | (0.0040) | (0.0044) |", "Table IV Panel D"),
        ],
        "math_or_logic_trace": "Star rule used in the paper: *** 1%, ** 5%, * 10%, two-sided. Internal-stakeholder post-crisis abnormal return: t=0.0049/0.0029=1.69, p=0.091, which merits only *; even allowing for rounding of the coefficient and standard error to four decimals, the smallest possible p-value is 0.082, still above 0.05, so ** is impossible. External-stakeholder post-crisis raw return: t=0.0057/0.0040=1.43, p=0.154, which merits no stars; the smallest p-value compatible with rounding is 0.146, still above 0.10, so even * is impossible. The crisis-period coefficients in the same panel check out correctly, so this error affects only the post-crisis reading, not the crisis finding.",
        "verification_script": s_stars,
        "verification_stdout": o_stars,
        "related_flag_ids": ["flg_4c8b01f829e1", "flg_46d19a0e13c4"],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Crisis-minus-post-crisis difference rows do not match the printed coefficients they subtract",
        "headline": "A headline crisis-versus-after difference does not equal the subtraction of its two printed coefficients",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("| CSR * Crisis | 0.0201*** | 0.0153*** |", "Table IV Panel A"),
            anchor("| CSR * Post-crisis | 0.0018 | 0.0020 |", "Table IV Panel A"),
            anchor("| CSR * (Crisis – Post-crisis) | 0.0183 | 0.0124 |", "Table IV Panel A"),
            anchor("| CSR * Crisis | 0.0149*** | 0.0097** | 0.0181*** 0.0122*** | 0.0180*** | 0.0129*** | 0.0206*** | 0.0163*** |", "Table V"),
            anchor("| CSR * Post-crisis | 0.0022 | 0.0023 | 0.0023 0.0034 | 0.0030 | 0.0036 | 0.0021 | 0.0025 |", "Table V"),
            anchor("| CSR * (Crisis – Post-crisis) | 0.0127 | 0.0076 | 0.0158 0.0088 | 0.0150 | 0.0093 | 0.0185 | 0.0138 |", "Table V"),
        ],
        "math_or_logic_trace": "A difference between two coefficients in the same regression must equal their subtraction. Table IV Panel A, abnormal returns: 0.0153-0.0020=0.0133, but the reported crisis-minus-post-crisis difference is 0.0124, a gap of 0.0009. Table V with CSR measured in 2005, abnormal returns: 0.0097-0.0023=0.0074, but the reported difference is 0.0076, a gap of 0.0002. Coefficients are printed to four decimals, so rounding alone can explain a gap of at most 0.00015; both gaps exceed that (the Panel A abnormal gap exceeds it sixfold, and the rounding-compatible range for the true Panel A difference, 0.0132 to 0.0134, does not overlap the reported range 0.01235 to 0.01245). The other checked difference rows match within rounding. One of the three printed numbers in each affected pair is therefore misstated; the crisis coefficient itself is strongly significant and the post-crisis coefficient insignificant, so the direction of the crisis-only finding is not overturned, but the printed difference magnitude cannot be exactly correct as shown.",
        "verification_script": s_diff,
        "verification_stdout": o_diff,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "medium",
        "title": "CSR measured at year-end 2008 cannot validate a pre-crisis effect because most of the crisis window precedes the measurement",
        "headline": "The 2008 CSR robustness check measures CSR partway through the crisis it is meant to predict",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("As in Lins, Volpin, and Wagner (2013) we define the financial crisis as the period from August 2008 to", "Section II.A Sample Construction", "text"),
            anchor("March 2009. August of 2008 preceded the September 2008 Lehman Brothers bankruptcy, while March of 2009", "Section II.A Sample Construction", "text"),
            anchor("straightforward way of checking this is to see whether our results still hold when CSR is measured at year-end", "Section III.G Further robustness tests", "text"),
            anchor("2008 when these excesses would arguably have already been cut. This is what we do in models (v) and (vi) of", "Section III.G Further robustness tests", "text"),
            anchor("Table V. Our findings persist: high CSR levels measured in the depth of the crisis are still associated with", "Section III.G Further robustness tests", "text"),
            anchor("higher crisis period returns.", "Section III.G Further robustness tests", "text"),
        ],
        "math_or_logic_trace": "Crisis window = August 2008 to March 2009 inclusive = 8 months. CSR in Table V columns (v)-(vi) is measured at year-end 2008, i.e. December 2008. Five of the eight crisis months (August-December 2008) end before that measurement date and only three (January-March 2009) follow it. Monthly stock returns in August-December 2008 therefore cannot have been caused by a CSR score recorded at the end of December 2008, and that score may itself reflect firms' crisis experiences and adjustments during those months. The column can document an association between mid-crisis CSR and full-window crisis returns, but it cannot corroborate the predetermined-CSR interpretation (based on CSR measured in 2006, before the crisis) that the surrounding text relies on. The 2005 and 2007 CSR columns, measured before August 2008, are not affected by this overlap.",
        "verification_script": s_time,
        "verification_stdout": o_time,
        "related_flag_ids": [],
    },
]

# Add readable summaries (kept separate above for clarity of construction)
summaries = [
    "Section III.E concludes that CSR paid off more in high-trust regions and describes the abnormal-return gap as substantial, but the direct high-minus-low test in Table IV Panel C gives p = 0.06 for raw returns (only marginal) and p = 0.64 for abnormal returns (no evidence of a difference). The abnormal-return difference is 0.0041 per unit of CSR, about 0.16 percentage points per month for a one-standard-deviation CSR increase, and is statistically indistinguishable from zero. This weakens the regional-trust channel claim: half of the headline evidence is null and the other half is borderline. It does not by itself overturn the main crisis-period CSR premium in Table IV Panel A, whose crisis coefficient is strongly significant and whose post-crisis coefficient is insignificant.",
    "In Table IV Panel D, the internal-stakeholder post-crisis abnormal-return coefficient of 0.0049 is marked with two stars, which by the paper's own star rule means significant at 5%, but its coefficient divided by its standard error (0.0049/0.0029) gives a two-sided p-value of about 0.09, enough only for one star. The external-stakeholder post-crisis raw-return coefficient of 0.0057 is marked with one star (10%), but 0.0057/0.0040 gives p of about 0.15, which merits no stars. Allowing for rounding of the printed numbers cannot rescue either marker. The crisis-period internal and external coefficients themselves have correct stars, so the finding that both components mattered during the crisis is unchanged; only the post-crisis persistence reading for these two cells is overstated.",
    "In Table IV Panel A, the abnormal-return crisis-minus-post-crisis difference is printed as 0.0124, yet the two printed coefficients it subtracts are 0.0153 (crisis) and 0.0020 (post-crisis), whose difference is 0.0133. In Table V, using CSR measured in 2005, the abnormal-return difference is printed as 0.0076, yet 0.0097 minus 0.0023 is 0.0074. These gaps are larger than rounding of four-decimal numbers can explain, while the other difference rows in Tables IV and V match within rounding. One number in each affected pair must be misstated. Because the crisis coefficient is strongly significant and the post-crisis coefficient is not, the qualitative crisis-only conclusion is unlikely to change, but the printed size of the crisis-versus-after gap is internally inconsistent.",
    "Table V columns (v) and (vi) are presented as a robustness check showing that results persist when CSR is measured at year-end 2008, deep inside the crisis. However, the crisis window runs from August 2008 to March 2009, so five of its eight months had already ended by the December 2008 measurement date. Returns in those months cannot reflect a CSR score recorded afterwards, and the 2008 score may itself have been shaped by how firms were faring during the crisis. This check therefore shows only that mid-crisis CSR is associated with full-window crisis returns; it cannot validate the predetermined-CSR logic of the main 2006 analysis. The checks using CSR measured in 2005 and 2007, both before the crisis, are unaffected.",
]
for t, s in zip(tickets, summaries):
    t["summary"] = s

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed coefficient divided by standard error, two-sided p-value, and expected stars (one star 10%, two stars 5%, three stars 1%) for all 42 reported coefficients in Table IV Panels A-D and Table V; only the two post-crisis component cells in Panel D mismatch, and both mismatch beyond any rounding of the printed numbers.",
        "Recomputed all 24 printed linear-difference rows in Tables IV and V (crisis minus post-crisis, crisis minus credit shock, post-crisis minus crisis, high minus low trust, and the internal/external component differences); 22 match the subtraction of the printed coefficients within rounding, and the two exceptions are ticketed.",
        "Recomputed the economic-size translations in the text: 0.0201 x 0.381 = 77 basis points per month per standard deviation in the crisis; high-trust 0.0275 x 0.381 = 1.05% versus low-trust 0.0154 x 0.381 = 59 basis points; internal component 0.0140 x 0.310 = 0.43 percentage points and external component 0.0185 x 0.189 = 0.35 percentage points for abnormal returns. All are arithmetically correct.",
        "Checked the narrative of Sections III.C-III.G against Tables IV and V: the Panel A crisis-only pattern, the Panel B credit-shock placebo (insignificant credit-shock coefficient, crisis difference p = 0.00), and the Panel D crisis-period component significance are all supported as printed; the regional-trust wording for abnormal returns and the year-end-2008 CSR timing are not, and are ticketed.",
        "Triaged the automated flags falling in this scope: the two Panel D post-crisis star flags are confirmed as real; the sample-size flag contrasting 412 firms in the Enron-period cross-section with 134,194 firm-months in Table V is dismissed because it compares different units, periods and exercises, and the text explains the small early-period sample by limited ESG coverage in 2000. Flags outside this scope (baseline cross-section tables and operating-performance tables) were not ticketed here.",
        "Compared observation counts within scope: Table IV Panels A, B and D all report 121,247 firm-months, Panel C reports 115,453 after matching headquarters regions, and Table V counts vary with the CSR measurement year and with including micro-cap firms, with no unexplained internal contradiction found beyond the ticketed timing overlap.",
    ],
}

out = root / "analysis" / "pkt_e290f611bd3d_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2))
print(f"wrote {out} with {len(tickets)} tickets")
