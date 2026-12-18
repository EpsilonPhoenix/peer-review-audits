import json, subprocess, sys, pathlib

verification_script = '''# Standalone check: text (Figure 2 passage, IHME accessed May 31, 2022)
# versus Table 2 (estimated cumulative deaths per million, as of May 31, 2022).
# All numbers below are hardcoded from those two places in the paper.
text_values = {
    "Western Pacific region": 300,
    "African region": 1774,
    "South-East Asia region": 2549,
    "Eastern Mediterranean region": 2779,
    "European region": 4144,
    "Region of the Americas": 4051,
}
table_values = {
    "Western Pacific region": 300.6,
    "African region": 1575.6,
    "South-East Asia region": 2545.6,
    "Eastern Mediterranean region": 2803.4,
    "European region": 4289.5,
    "Region of the Americas": 3995.5,
}
# Rounding a whole-number text value can explain at most about 0.5 per million
# (plus about 0.05 from the one-decimal Table 2 value), i.e. about 0.55.
for region in text_values:
    text = text_values[region]
    table = table_values[region]
    diff = text - table
    pct_vs_table = diff / table * 100
    print(f"{region}: text={text} table={table} diff_text_minus_table={diff:.1f} diff_pct_vs_table={pct_vs_table:.2f}% exceeds_rounding={abs(diff) > 0.55}")
reported_africa = 165
print(f"Africa ratio using text value: {1774 / reported_africa:.4f}")
print(f"Africa ratio using Table 2 value: {1575.6 / reported_africa:.4f}")
'''

proc = subprocess.run([sys.executable, "-c", verification_script], capture_output=True, text=True)
print(proc.stdout)
print(proc.stderr, file=sys.stderr)
assert proc.returncode == 0
stdout = proc.stdout.strip()

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "Regional estimated death rates in the text do not match Table 2",
            "headline": "The death rates described in the text do not match the death rates in Table 2, even though both are presented as coming from the same source on the same date.",
            "impact_tier": "major",
            "summary": (
                "The paper gives two different sets of estimated COVID-19 deaths per million people for the same WHO regions, "
                "both presented as Institute for Health Metrics and Evaluation (IHME) estimates as of May 31, 2022. In the "
                "regional-differences text the African region is 1774 per million, but Table 2 gives 1575.6 (a difference of 198.4, "
                "with the text value 12.6% higher). Europe is 4144 in the text versus 4289.5 in Table 2 (difference 145.5), the Region "
                "of the Americas is 4051 versus 3995.5 (difference 55.5), and the Eastern Mediterranean region is 2779 versus 2803.4 "
                "(difference 24.4). These gaps are far larger than rounding the text values to whole numbers could explain. The "
                "mismatch matters most for Africa: the text says the estimated rate is more than ten times the reported rate of 165 "
                "per million, which is true for 1774 (10.75 times) but not for the Table 2 value of 1575.6 (9.55 times). The overall "
                "ranking of regions and the broad conclusion of large regional differences and heavy undercounting are unchanged, "
                "but at least one of the two sets of magnitudes is wrong and readers cannot tell which values to cite."
            ),
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "165 per million population; however, the total death rate",
                    "location": "Regional differences in mortality rates: African region reported death rate",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "1774 per million population",
                    "location": "Regional differences in mortality rates: African region estimated death rate in text",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| African region | 3·5% | 1·9% | –1·5% | 1575·6 |",
                    "location": "Table 2: African region row, estimated cumulative deaths per million population",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "4144 per million population",
                    "location": "Regional differences in mortality rates: European region estimated death rate in text",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "4051 per million population",
                    "location": "Regional differences in mortality rates: Region of the Americas estimated death rate in text",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| Region of the Americas | 2·0% | 1·5% | –0·5% | 3995·5 |",
                    "location": "Table 2: Region of the Americas row, estimated cumulative deaths per million population",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "2779 per million",
                    "location": "Regional differences in mortality rates: Eastern Mediterranean region estimated death rate in text",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "2803·4 4289·5 2545·6",
                    "location": "Table 2: estimated cumulative deaths per million for Eastern Mediterranean region, European region, and South-East Asia region, in that order",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": (
                "Both sets purport to be the same quantity: estimated cumulative COVID-19 deaths per million population by WHO region "
                "as of May 31, 2022, from IHME (Figure 2 text and caption say IHME accessed May 31, 2022; Table 2 heading says as of "
                "May 31, 2022). Subtracting Table 2 from the text gives: African region 1774 - 1575.6 = 198.4 (12.59% of the Table 2 "
                "value); European region 4144 - 4289.5 = -145.5 (-3.39%); Region of the Americas 4051 - 3995.5 = 55.5 (1.39%); Eastern "
                "Mediterranean 2779 - 2803.4 = -24.4 (-0.87%); South-East Asia 2549 - 2545.6 = 3.4 (0.13%); Western Pacific 300 - 300.6 = -0.6. "
                "Whole-number rounding of the text plus one-decimal rounding in Table 2 can explain only about 0.55 per million, so the "
                "African, European, Americas, Eastern Mediterranean, and South-East Asia gaps cannot be rounding of one shared value. "
                "For Africa's reported rate of 165 per million, 1774/165 = 10.7515 (more than ten times, as the text states) whereas "
                "1575.6/165 = 9.5491 (not more than ten times). Hence the 'more than ten times' statement depends on using the text value "
                "rather than the Table 2 value. Region ordering is the same in both sets, so this distorts magnitudes and one specific "
                "multiplier claim without overturning the qualitative ranking."
            ),
            "verification_script": verification_script,
            "verification_stdout": stdout,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Triaged the single deterministic sample-drift flag (276277 to 47) and dismissed it as a false positive: 276,277 are adjacent reference numbers after a work-from-home sentence and 47 people refers to the first 47 people diagnosed in Europe, which are unrelated contexts with no sample attrition.",
        "Recomputed every Table 2 growth difference (actual minus projected) for all 21 region and country rows from the displayed one-decimal values: 17 rows match exactly and 4 rows (African region, Germany, Italy, Taiwan Province of China) differ by 0.1 percentage points, which lies within the range attainable when differences are calculated from unrounded inputs and then rounded, with no sign change, so no arithmetic ticket was opened for those rows.",
        "Checked the global death-toll ratio: 17.2 million estimated divided by 6.9 million reported equals 2.49, supporting the statement that the estimate is more than twice the reported number.",
        "Checked the early-outbreak doubling example: a 3-day doubling time over 30 days gives ten doublings and 2^10 = 1024, as stated.",
        "Checked the value-of-life arithmetic illustration: 3900 deaths per million equals 0.39% of the population, 70 times 0.39% equals 27.3% (stated as 27%), 0.2% times 70 equals 14%, and $4.5 million divided by $63500 is about 71 (stated as approximately 70), all consistent with the rounded inputs used.",
        "Compared all six WHO-region estimated deaths-per-million values in the regional-differences text and Figure 2 passage with Table 2 for the same May 31, 2022 IHME quantity, computed text-minus-table differences and percentage differences, and checked the African more-than-ten-times multiplier under both values (10.7515 using the text value and 9.5491 using the Table 2 value).",
        "Checked Table 2 narrative statements against the table itself: all WHO regions have negative actual-minus-expected growth, Taiwan Province of China and the United States are the positive country exceptions shown, and the Western Pacific, Eastern Mediterranean, and Americas shortfalls are the smallest in magnitude among regions, as stated."
    ]
}

out = pathlib.Path("analysis/pkt_6f4304da51ec_submission.json")
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out}")
