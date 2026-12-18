import json, subprocess, sys, pathlib

def run_script(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise RuntimeError(f"script failed\n{p.stderr}\n{code}")
    return p.stdout.strip()

script1 = """import math
# Counts printed above the bars in Figure 2 (Section 3), for samples ending in 0, 1, ..., 9.
observed = [114, 54, 52, 39, 60, 64, 53, 53, 37, 34]
total = sum(observed)
expected = total / 10
chi2 = sum((o - expected) ** 2 / expected for o in observed)
reported = 108.475
# Alternative expected counts proportional to integers 1-95 ending in each digit:
# endings 1-5 occur 10 times, endings 0 and 6-9 occur 9 times.
expected_alt = [total * 9 / 95] + [total * 10 / 95] * 5 + [total * 9 / 95] * 4
chi2_alt = sum((o - e) ** 2 / e for o, e in zip(observed, expected_alt))
def chi2_sf(x, df=9):
    a = df / 2
    z = x / 2
    q = math.erfc(math.sqrt(z))
    cur = 0.5
    while cur < a - 1e-12:
        q = q + math.exp(cur * math.log(z) - z - math.lgamma(cur + 1))
        cur += 1.0
    return q
print(f"total={total} expected_per_digit={expected}")
print(f"recomputed_chi2={chi2:.4f} reported_chi2={reported} difference={reported - chi2:.4f}")
print(f"chi2_with_integer_availability_expected={chi2_alt:.4f}")
print(f"df=9 p_value={chi2_sf(chi2):.3e}")
print(f"critical_value_df9_alpha0.001=27.877 recomputed_exceeds_critical={chi2 > 27.877}")
"""

script2 = """# Bar labels in Figure 1 (Section 3), for individual sample sizes 1 to 55 in order.
counts_sizes_1_to_55 = [2, 1, 2, 5, 7, 9, 8, 9, 5, 19, 10, 17, 8, 12, 13, 10, 8, 8, 7, 26, 16, 11, 3, 16, 19, 15, 10, 13, 9, 26, 11, 7, 11, 8, 13, 4, 8, 3, 7, 23, 12, 7, 1, 8, 4, 6, 5, 2, 2, 10, 2, 4, 9, 7, 3]
total_studies = 560
plotted = sum(counts_sizes_1_to_55)
omitted = total_studies - plotted
print(f"figure1_bars_sizes_1_to_55={len(counts_sizes_1_to_55)} plotted_studies={plotted}")
print(f"omitted_studies_sizes_56_to_95={omitted} omitted_pct={omitted / total_studies * 100:.1f}%")
print(f"reported_overall_range=1_to_95 figure1_last_size=55")
"""

script3 = """import math
# Table 1, Ethnomethodology row: 2 included studies, High 55, Low 11, Mean 31, Median 31, St. Dev. 27.6.
n_included = 2
high = 55
low = 11
reported_mean = 31
reported_median = 31
reported_sd = 27.6
# With n=2 the only two values are 55 and 11, so mean and median must both be their average.
implied_mean = (high + low) / 2
implied_median = implied_mean
dev_sq_sum = (high - implied_mean) ** 2 + (low - implied_mean) ** 2
sample_sd = math.sqrt(dev_sq_sum / (n_included - 1))
population_sd = math.sqrt(dev_sq_sum / n_included)
print(f"implied_mean={implied_mean} reported_mean={reported_mean}")
print(f"implied_median={implied_median} reported_median={reported_median}")
print(f"sample_sd={sample_sd:.2f} population_sd={population_sd:.2f} reported_sd={reported_sd}")
"""

script4 = """# Table 1, Symbolic interactionism row: 12 included studies, High 4, Low 87, Mean 33, Median 28.
n_included = 12
reported_high = 4
reported_low = 87
reported_mean = 33
reported_median = 28
print(f"high={reported_high} low={reported_low} mean={reported_mean} median={reported_median}")
print(f"high_less_than_low={reported_high < reported_low}")
print(f"mean_greater_than_reported_high={reported_mean > reported_high}")
print(f"mean_less_than_reported_low={reported_mean < reported_low}")
print(f"median_greater_than_reported_high={reported_median > reported_high}")
"""

script5 = """# Table 1 found and included counts for all 26 approaches, in table order.
rows = [
    ("Action research", 140, 28), ("Case study", 1401, 179), ("Collaborative research", 8, 2),
    ("Content analysis", 213, 42), ("Critical/emancipatory research", 6, 3), ("Discourse analysis", 157, 44),
    ("Ecological Psychology", 0, 0), ("Educational ethnography", 0, 0), ("Education connoisseurship", 0, 0),
    ("Ethnographic contents analysis", 2, 2), ("Ethnography of communication", 1, 1), ("Ethnomethodology", 7, 2),
    ("Ethnoscience", 0, 0), ("Event structure", 0, 0), ("Grounded theory", 429, 174),
    ("Holistic ethnography", 1, 0), ("Hermeneutics", 19, 9), ("Heuristic research", 0, 0),
    ("Life history", 61, 35), ("Naturalistic enquiry", 2, 1), ("Phenomenology", 57, 25),
    ("Qualitative evaluation", 7, 1), ("Reflective phenomenology", 0, 0), ("Structural ethnography", 0, 0),
    ("Symbolic interactionism", 22, 12), ("Transcendental realism", 0, 0),
]
zero_found = [name for name, found, included in rows if found == 0]
found_but_none_included = [name for name, found, included in rows if found > 0 and included == 0]
print(f"approaches={len(rows)} found_total={sum(f for _, f, _ in rows)} included_total={sum(i for _, _, i in rows)}")
print(f"zero_found_count={len(zero_found)} {zero_found}")
print(f"found_but_none_included={found_but_none_included}")
print(f"text_claim_zero_found=7 text_claim_further_none_included=1")
"""

script6 = """# Bar labels in Figure 1 for individual sample sizes 1 to 50, in order.
counts_sizes_1_to_50 = [2, 1, 2, 5, 7, 9, 8, 9, 5, 19, 10, 17, 8, 12, 13, 10, 8, 8, 7, 26, 16, 11, 3, 16, 19, 15, 10, 13, 9, 26, 11, 7, 11, 8, 13, 4, 8, 3, 7, 23, 12, 7, 1, 8, 4, 6, 5, 2, 2, 10]
total = 560
under_50 = sum(counts_sizes_1_to_50[:49])
exactly_50 = counts_sizes_1_to_50[49]
at_or_under_50 = sum(counts_sizes_1_to_50)
print(f"under_50_sizes_1_to_49={under_50} pct={under_50 / total * 100:.1f}%")
print(f"exactly_50={exactly_50} at_or_under_50={at_or_under_50} pct_at_or_under_50={at_or_under_50 / total * 100:.1f}%")
print(f"reported_pct_under_50=85 matches_at_or_under_50_not_under_50")
# Cross-checks from the same Figure 1 counts (sizes above 50 are all above each threshold below):
print(f"size_20_or_under={sum(counts_sizes_1_to_50[:20])} pct={sum(counts_sizes_1_to_50[:20]) / total * 100:.1f}%")
print(f"size_25_or_under={sum(counts_sizes_1_to_50[:25])} pct={sum(counts_sizes_1_to_50[:25]) / total * 100:.1f}%")
print(f"size_15_or_over={total - sum(counts_sizes_1_to_50[:14])} pct={(total - sum(counts_sizes_1_to_50[:14])) / total * 100:.1f}%")
"""

scripts = [script1, script2, script3, script4, script5, script6]
stdouts = [run_script(s) for s in scripts]
for i, o in enumerate(stdouts, 1):
    print(f"--- script {i} stdout ---")
    print(o)

def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text"}

header_anchor = anchor("|  |  |  | High | Low | Mode | Mean | Medi\nan | St.\nDev. |", "Section 3 Results, Table 1 column headings")

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Reported chi-square value does not match the counts in Figure 2",
        "headline": "The main round-number test result is overstated when recalculated from the chart",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            anchor('A Chi-squared "goodness-of-fit" test16 was then used to test the null hypothesis\nthat samples used in qualitative studies are equally likely to end on any integer.\nResults from the test indicate that Chi-square = 108.475; p=0.000, as a result the\nnull hypothesis is rejected17. [35]', "Section 3 Results, paragraph after Figure 2"),
            anchor("Figure 2: Number of studies with a sample ending in each integer [34]", "Section 3 Results, Figure 2 caption"),
            anchor("the sample sizes ending in a zero account (i.e. studies with 10, 20, 30\nparticipants etc.) for 114 of the studies in the sample.", "Section 3 Results, discussion of Figure 1"),
        ],
        "summary": "Section 3 reports Chi-square = 108.475 (p=0.000) for the test that sample sizes are equally likely to end on any digit. Figure 2 prints counts for endings 0 to 9 of 114, 54, 52, 39, 60, 64, 53, 53, 37 and 34, which sum to the stated sample of 560 studies, and the text confirms 114 for endings in zero. Under the stated equal-likelihood null the expected count is 56 per ending, giving a chi-square of 82.4286, not 108.475, a difference of 26.0464. The corrected value is still far above the 27.877 critical value at the 0.001 level for 9 degrees of freedom (p is about 5.3e-14), so rejecting the null and the main conclusion about excess multiples of ten do not change, but the reported strength of evidence is misstated.",
        "math_or_logic_trace": "Figure 2 counts (0-9): 114, 54, 52, 39, 60, 64, 53, 53, 37, 34; sum = 560. Expected under the paper's stated null = 560/10 = 56 per ending. Contributions (observed-56)^2/56 are 60.0714, 0.0714, 0.2857, 5.1607, 0.2857, 1.1429, 0.1607, 0.1607, 6.4464 and 8.6429, summing to 82.4286. Reported 108.475 minus 82.4286 = 26.0464. Expected counts proportional to how many integers from 1 to 95 end in each digit (9 for endings 0, 6, 7, 8, 9 and 10 for endings 1-5) give 90.15, also not 108.475, as shown in the verification script.",
        "verification_script": script1,
        "verification_stdout": stdouts[0],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Figure 1 stops at sample size 55 and omits larger studies",
        "headline": "A main chart stops at 55 participants and leaves out the largest studies",
        "impact_tier": "major",
        "claim_ids": ["C2", "C3"],
        "direction": "weakens",
        "anchors": [
            anchor("Figure 1: Number of studies by each individual sample size [31]", "Section 3 Results, Figure 1 caption"),
            anchor("Table 1 shows that the overall range of the numbers of participants used was\nfrom 95 (using a case study approach) to 1 (also using a case study and a life\nhistory approach).", "Section 3 Results, Table 1 discussion"),
            anchor("continues with the prevalence of studies using 50 and 60 as their sample size\ncomparative to the numbers around them (i.e. 50 is the most prevalent sample\nsize with samples using any number from 50-59, and the same for 60).", "Section 3 Results, discussion of Figure 1 pattern"),
        ],
        "summary": "Figure 1 is presented as showing how many studies used each individual sample size, and the text and Table 1 give an overall range of 1 to 95 participants. As printed, Figure 1 has 55 bars for sample sizes 1 to 55 only. Their labels sum to 501 studies, leaving 59 studies (10.5% of the 560) with sizes 56 to 95 unplotted, with no axis break or note in the figure. The surrounding text even discusses size 60 in the 60-69 range, which cannot be seen in the figure as printed. The peaks at 20, 30 and 40 and the statistics reported in the text appear to use the full sample, so the main multiples-of-ten pattern is still visible, but the published chart is incomplete and understates the right-hand tail.",
        "math_or_logic_trace": "Figure 1 bar labels for sizes 1-55 sum to 501 (verification script lists all 55 labels in order). Stated total sample = 560, so 560-501 = 59 studies are missing from the chart, i.e. 59/560 = 10.5%. The stated overall maximum is 95, well above the figure's last plotted size of 55, confirming sizes 56-95 are omitted without any note.",
        "verification_script": script2,
        "verification_stdout": stdouts[1],
        "related_flag_ids": [],
    },
    {
        "violation_type": "impossible_statistic",
        "severity": "low",
        "title": "Ethnomethodology row in Table 1 is internally impossible for two studies",
        "headline": "One small group's averages cannot come from its stated highest and lowest sizes",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "neutral",
        "anchors": [
            anchor("| Ethno-\nmethodolgy | 7 | 2 | 55 | 11 | - | 31 | 31 | 27.6 |", "Section 3 Results, Table 1 Ethnomethodology row"),
            header_anchor,
        ],
        "summary": "The Ethnomethodology row of Table 1 lists 2 included studies, with highest size 55, lowest size 11, mean 31, median 31 and standard deviation 27.6. With exactly two integer sample sizes the two values must be 11 and 55, so the mean and median must both be 33, not 31. Their sample standard deviation would be 31.1 and their population standard deviation 22.0, neither of which is the reported 27.6. The row cannot be correct as printed under either convention. This group contains only 2 studies and the overall Table 1 totals still reconstruct to the reported overall mean and standard deviation, so the main findings are unaffected.",
        "math_or_logic_trace": "n=2, high=55, low=11 forces the values to be {11, 55}. Mean = (11+55)/2 = 33 and median = 33, contradicting reported mean 31 and median 31. Squared deviations from 33 sum to 484; sample standard deviation = sqrt(484/1) = 31.11 and population standard deviation = sqrt(484/2) = 22.00, contradicting reported 27.6.",
        "verification_script": script3,
        "verification_stdout": stdouts[2],
        "related_flag_ids": [],
    },
    {
        "violation_type": "impossible_statistic",
        "severity": "low",
        "title": "Symbolic interactionism highest and lowest sizes are reversed in Table 1",
        "headline": "One group's highest and lowest sizes appear swapped in Table 1",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "neutral",
        "anchors": [
            anchor("| Symbolic\ninteractionism | 22 | 12 | 4 | 87 | - | 33 | 28 | 26.5 |", "Section 3 Results, Table 1 Symbolic interactionism row"),
            header_anchor,
        ],
        "summary": "The Symbolic interactionism row of Table 1 lists a highest sample size of 4 and a lowest sample size of 87, with mean 33 and median 28 for 12 studies. A highest value cannot be below the lowest value, and a mean of 33 cannot be above a highest value of 4 or below a lowest value of 87. The row is impossible as printed and the two range figures appear transposed (highest 87, lowest 4 would be compatible with the reported mean and median). The overall Table 1 range of 1 to 95 and the main conclusions are unaffected.",
        "math_or_logic_trace": "Printed high=4, low=87 violates high >= low. Reported mean=33 satisfies 33 > 4 (above the printed high) and 33 < 87 (below the printed low), and reported median=28 > 4 likewise. A group mean must lie between the group's lowest and highest values, so the printed range cannot coexist with the printed mean and median.",
        "verification_script": script4,
        "verification_stdout": stdouts[3],
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Text undercounts approaches that returned no studies in Table 1",
        "headline": "The text says seven approaches found nothing, but its own table shows nine",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "neutral",
        "anchors": [
            anchor("Of the\n26 approaches identified by TESCH, seven did not return any studies that fitted\nthe search criteria, and a further one did not return any studies into the sample\nonce the inclusion criteria were applied.", "Section 3 Results, discussion of Table 1 by approach"),
            anchor("| Holistic\nethnography | 1 | 0 | - | - | - | - | - | - |", "Section 3 Results, Table 1 Holistic ethnography row"),
            anchor("| TOTAL | 2533 | 560 | 95 | 1 | 30 | 31 | 28 | 18.7 |", "Section 3 Results, Table 1 TOTAL row"),
        ],
        "summary": "Section 3 states that seven of the 26 TESCH approaches returned no studies fitting the search criteria, with a further one returning none after the inclusion criteria were applied. Counting the found column of the paper's own Table 1, nine approaches have zero found: Ecological Psychology, Educational ethnography, Education connoisseurship, Ethnoscience, Event structure, Heuristic research, Reflective phenomenology, Structural ethnography and Transcendental realism. Holistic ethnography (1 found, 0 included) is the separate further case with none in the final sample. The correct count from the table is therefore nine with none found plus one found-but-none-included, i.e. ten with none in the final sample, not seven plus one. The totals of 2,533 found and 560 included still reconcile, so the main findings are unaffected.",
        "math_or_logic_trace": "Table 1 found counts for the 26 approaches contain nine zeros (listed in the summary and printed by the verification script), and exactly one approach with found > 0 but included = 0 (Holistic ethnography, 1 found, 0 included). Nine plus one = 10 approaches contribute no included studies. The text's seven plus one = 8 contradicts the table's 9 plus 1 = 10, while the column sums 2,533 and 560 match the TOTAL row.",
        "verification_script": script5,
        "verification_stdout": stdouts[4],
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Percentage said to lie under 50 actually counts sizes of exactly 50",
        "headline": "The share under 50 participants is overstated by including exactly 50",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            anchor("Finally, 85% met RITCHIE et al.'s\n(2003) assertion that qualitative samples \"often lie under 50\" (p.84). [41]", "Section 3 Results, guideline comparison bullets"),
            anchor("Figure 1: Number of studies by each individual sample size [31]", "Section 3 Results, Figure 1 caption"),
            anchor("Five hundred and sixty studies were\nidentified that fitted the inclusion criteria.", "Abstract"),
        ],
        "summary": "The guideline comparison reports that 85% of studies met Ritchie et al.'s assertion that qualitative samples often lie under 50. From the Figure 1 counts, sample sizes 1 to 49 sum to 466 studies, which is 83.2% of 560, while adding the 10 studies of exactly 50 gives 476, which is exactly 85.0%. The reported 85% therefore matches counting sizes of 50 or under, not under 50. The neighbouring guideline percentages in the same bullet do check out from the same counts (186 studies of 20 or under = 33.2%, 251 of 25 or under = 44.8%, and 446 of 15 or over = 79.6%), so this is a localised boundary error in one secondary comparison and does not affect the main conclusion.",
        "math_or_logic_trace": "Figure 1 counts for sizes 1-49 sum to 466; 466/560 = 83.2%. Size 50 contributes 10 studies, so sizes 1-50 sum to 476; 476/560 = 85.0%, exactly the reported percentage. Studies of exactly 50 do not lie under 50, so the under-50 share should be reported as about 83%, not 85%.",
        "verification_script": script6,
        "verification_stdout": stdouts[5],
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Combined the two halves of Table 1 by methodological approach: found counts sum to 2,533 and included counts sum to 560, matching the Table 1 TOTAL row, so the automated table-total flags on the second half alone are split-table artefacts",
        "Checked the automated sample-size drift flag: the 350 participants in the Discussion belong to a cited Mohrman et al. study, and 25 in the Results is a cited guideline threshold, while Mason's own sample is 560 throughout, so that flag is a false positive",
        "Recomputed Table 1 percentages: case study 179 of 1,401 found = 12.8%, grounded theory 174 of 429 = 40.6%, together 353 of 560 = 63.0%; endings in zero 114 of 560 = 20.4%; 20 or under 186 of 560 = 33.2%; 10, 20, 30 and 40 together 94 of 560 = 16.8%",
        "Reconstructed the overall mean and standard deviation from the Table 1 group means, standard deviations and included counts: weighted mean about 31.0 and overall standard deviation about 18.7, matching the TOTAL row within rounding",
        "Checked every Table 1 row for mean, median and mode lying between its lowest and highest sizes and for a feasible standard deviation given its range; checked the one-, two- and three-study rows exactly, which match the sample-standard-deviation convention except for Ethnomethodology",
        "Counted approaches with more than 10 studies in Table 1: nine found and eight after inclusion, matching the text; counted zero-found approaches as nine plus one found-but-none-included, contradicting the text's seven plus one",
        "Read the bar labels in Figure 1 (55 bars, sizes 1-55, summing to 501) and Figure 2 (endings 0-9 summing to 560) and cross-checked them against the text's 114 endings in zero, 186 studies of 20 or under, and the guideline percentages for 15 or over and 25 or under",
        "Recomputed the Figure 2 chi-square test under the paper's stated equal-likelihood null (82.4286) and under expected counts proportional to integers 1-95 ending in each digit (90.15); neither gives the reported 108.475, and both still reject the null",
        "Checked the paper's reported randomness-of-fluctuations statistic (5.17, p=0.00025) as far as its footnote definition allows; no formula, distribution or degrees of freedom are given, so no ticket was opened on that test alone",
        "Verified the median of 28 from the Figure 1 cumulative counts (276 studies up to size 27 and 289 up to size 28, so the middle values are 28) and the tied modal sizes 20 and 30 with 26 studies each",
    ],
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_69af6299327c/data/papers/10_17169_fqs_11_3_1428_220abc6edb/analysis/pkt_d7d05fd948a9_submission.json")
out.write_text(json.dumps(submission, indent=2) + "\n", encoding="utf-8")
print("wrote", out)
