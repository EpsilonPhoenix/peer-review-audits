import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_a8dd0a183299/data/papers/10_1093_restud_rdab030_348adee843")
paper = (root/"parsed/paper.md").read_bytes().decode("utf-8", errors="ignore")

def q(snippet):
    assert snippet in paper, f"ANCHOR NOT FOUND: {snippet!r}"
    return snippet

def anchor(snippet, location, kind):
    return {"exact_quote": q(snippet), "location": location, "source_kind": kind}

script1 = (root/"analysis/verify_ticket1.py").read_text()
script2 = (root/"analysis/verify_ticket2.py").read_text()
out1 = subprocess.run([sys.executable, str(root/"analysis/verify_ticket1.py")], capture_output=True, text=True, check=True).stdout.rstrip("\n")
out2 = subprocess.run([sys.executable, str(root/"analysis/verify_ticket2.py")], capture_output=True, text=True, check=True).stdout.rstrip("\n")

ticket1 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Section 6.2.4 text misreports Table 4 columns 4 and 6",
    "headline": "Two sensitivity results are quoted with different numbers in the text and in Table 4",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "neutral",
    "summary": (
        "In the discussion of Table 4, the column without the original regional controls is quoted with a "
        "standard error of 0.134, whereas Table 4 reports 0.107 for that column. The column adding "
        "production controls is quoted in the text as -0.293 with a standard error of 0.125, whereas Table 4 "
        "reports -0.290 with a standard error of 0.129. The text values for that column match a different "
        "appendix specification (Table C4, column 2) that combines two sets of controls. The sign and the "
        "5% significance conclusion are unchanged under either set of numbers, and the preferred specification "
        "is reported correctly, so this is a localized reporting error rather than a result-changing one."
    ),
    "anchors": [
        anchor("with a point estimate of -0.314 and an exposure-robust standard error of 0.134",
               "Section 6.2.4, discussion of Table 4 column 4 (no regional controls)", "text"),
        anchor("regression coefficient of -0.293 and an exposure-robust standard error of 0.125",
               "Section 6.2.4, discussion of Table 4 column 6 (production controls)", "text"),
        anchor("| Coefficient | -0.596 | -0.489 | -0.267 | -0.314 | -0.310 | -0.290 | -0.432 |",
               "Table 4, coefficient row, columns 1-7", "table"),
        anchor("| Regional controls | (0.114) | (0.100) | (0.099) | (0.107) | (0.134) | (0.129) | (0.205) |",
               "Table 4, standard-error row, columns 1-7", "table"),
        anchor("| Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |",
               "Appendix Table C4, coefficient row, column 2", "table"),
    ],
    "math_or_logic_trace": (
        "Column 4: Table 4 reports -0.314 (0.107), so t = -0.314/0.107 = -2.935 (normal p = 0.0033). "
        "The text reports the same point estimate with SE 0.134, giving t = -2.343 (p = 0.0191). "
        "The text standard error is 0.027 (25.2%) larger than the table value; 0.134 is the Table 4 "
        "standard error printed for column 5. Column 6: Table 4 reports -0.290 (0.129), t = -2.248 "
        "(p = 0.0246). The text reports -0.293 (0.125), t = -2.344 (p = 0.0191); those two numbers are "
        "exactly the Appendix Table C4 column 2 entries for a different, combined-control specification. "
        "Both pairs remain negative and significant at 5%, so the error does not change any conclusion."
    ),
    "verification_script": script1,
    "verification_stdout": out1,
}

ticket2 = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "Stringent Table 4 columns 6-7 and the combined-control check lose 5% significance under null-imposed intervals",
    "headline": "The strictest control specifications are not statistically significant under the paper's own wider confidence intervals",
    "impact_tier": "major",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "summary": (
        "The paper presents the later Table 4 columns as showing that the manufacturing-employment result is "
        "stable under stricter controls, and describes the appendix combined-control results as stable across "
        "specifications. That stability holds for the point estimates, but not for 5% statistical significance "
        "under the paper's alternative null-imposed confidence intervals in Appendix Table C2: the production-control "
        "column's interval is [-0.699, 0.002] and the industry fixed-effect column's interval is [-1.207, 0.122], "
        "both of which include zero, even though their Table 4 standard errors imply t-statistics above 2. "
        "The combined-control specification in Appendix Table C4, column 4 (-0.232, standard error 0.122) is also "
        "not significant at 5% (t = -1.90). The preferred column 3 interval [-0.568, -0.028] still excludes zero, "
        "so the main result survives; the fragility concerns the stricter robustness columns. A footnote also "
        "summarizes the null-imposed widening as 30-50%, but column 7 is 65% wider than its normal interval."
    ),
    "anchors": [
        anchor("Broadly, these results demonstrate the stability of the SSIV regression coefficient under alternative",
               "Section 6.2.4, summary of Table 4 columns 5-7", "text"),
        anchor("The regression coefficients remain stable across all specifications",
               "Section 6.2.4, summary of Appendix Table C4", "text"),
        anchor("more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected",
               "Section 6.2.4, footnote on null-imposed confidence intervals", "footnote"),
        anchor("| Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |",
               "Appendix Table C2, null-imposed confidence interval row (lower bounds)", "table"),
        anchor("| the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |",
               "Appendix Table C2, null-imposed confidence interval row (upper bounds)", "table"),
        anchor("| Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |",
               "Appendix Table C4, coefficient row, column 4", "table"),
        anchor("lt | (0.093) | (0.125) | (0.115) | (0.122) |",
               "Appendix Table C4, standard-error row, column 4", "table"),
    ],
    "math_or_logic_trace": (
        "Normal-interval width = 2 x 1.96 x Table 4 SE. Column 6: null-imposed width = 0.002 - (-0.699) = 0.701 "
        "vs normal width 2x1.96x0.129 = 0.506, i.e. 38.6% wider, and the interval includes zero (upper bound 0.002), "
        "despite t = -0.290/0.129 = -2.248 in Table 4. Column 7: width = 0.122 - (-1.207) = 1.329 vs normal "
        "2x1.96x0.205 = 0.804, i.e. 65.4% wider (outside the footnoted 30-50% range; using a t critical value "
        "near 1.98 for 136 clusters still gives about 64%), and the interval includes zero, despite "
        "t = -0.432/0.205 = -2.107. Columns 1-5 null widths are 33-48% wider and exclude zero. "
        "Appendix Table C4 column 4: t = -0.232/0.122 = -1.902, normal p = 0.057, not significant at 5%. "
        "Preferred specification (Table 4 column 3) null interval [-0.568, -0.028] excludes zero, so this "
        "weakens only the stringent-control robustness claim, not the headline column-3 estimate."
    ),
    "verification_script": script2,
    "verification_stdout": out2,
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": (
        "Apart from the two tickets above, the empirical application verified clean on internal-consistency checks: "
        "sample counts (722 commuting zones x 2 periods = 1,444; 397 industries x 2 = 794, plus 2 service observations "
        "in column 1 = 796); Table 1 effective sample sizes reproduce from the reported service-sector weights "
        "(71.9% and 79.5% pooling to 0.757 gives 1/HHI of 3.5 industry-periods and 1.7 SIC3 groups); Table 3 counts "
        "10 of 12 balance and pre-trend tests as not rejected at 5%; all Table 4 first-stage F-statistics exceed 10; "
        "the Figure C1 slope ratio reproduces the column 3 estimate up to rounding of the printed slopes; and the "
        "Appendix Table C5 overidentification p-value (chi-squared 10.92 on 7 degrees of freedom, p = 0.142) is "
        "arithmetically correct. The single automated forensics flag (a percentage column in the Monte-Carlo appendix "
        "summing to 57.1%) is a false positive because those entries are simulated rejection rates that need not sum "
        "to 100%. No replication files were present in the workspace, so shock and share construction could not be re-run; "
        "this audit is an internal-consistency audit of the reported tables and text."
    ),
    "checks_performed": [
        "Recomputed coefficient/standard-error t-statistics and normal p-values for all 12 Table 3 balance and pre-trend tests (Panel A: 5 industry controls; Panel B: 5 regional controls plus 1970s and 1980s pre-trends), Table 4 columns 1-7, Appendix Tables C1, C3, C4 and C5; verified 5% significance decisions, with the Table 3 count of 10 of 12 not rejected at 5% confirmed (foreign-born t = 3.07, p = 0.002, survives Bonferroni across 12 tests with adjusted p = 0.026; 1970s pre-trend t = 2.39, p = 0.017 does not survive Bonferroni).",
        "Verified Table 1 arithmetic: pooled service weights (0.719+0.795)/2 = 0.757 reproduce the largest SIC3 weight 0.757, and 1/HHI values 3.5 (industry-periods) and 1.7 (SIC3) when the zero-shock service sector is included versus 191.6 and 58.4 for manufacturing only; checked the weighted variance decomposition between Table 1 columns 2 and 3 (20.92 vs 20.44) against the reported period means 3.6 and 12.6.",
        "Verified Table 2 intra-class correlations: industry ICC 0.169 (0.047) is significant (t = 3.60), SIC3 0.073 (0.057), SIC2 0.047 (0.052) and 10-sector 0.016 (0.022) are not; clustering at SIC3 nests the 4-digit industry level, consistent with the stated rationale.",
        "Verified Table 4 first-stage F-statistics all exceed 10 (185.6, 166.7, 123.6, 272.4, 64.6, 63.3, 27.6) and sample counts 722x2 = 1,444 region-periods and 397x2 = 794 industry-periods (796 including service in column 1).",
        "Compared every number quoted in Section 6.2.4 prose against Tables 4, C2 and C4, finding the column 4 standard error and column 6 coefficient/standard error mismatches reported in Ticket 1; all other quoted values (columns 1, 2, 3, 5, 7) match.",
        "Computed null-imposed interval widths from Appendix Table C2 against normal intervals implied by Table 4 standard errors (33-48% wider for columns 1-6, 65.4% for column 7) and checked whether each interval includes zero, finding columns 6 and 7 include zero while preferred column 3 excludes it (Ticket 2).",
        "Checked Appendix Table C1 other outcomes under the preferred specification (unemployment 0.063 (0.060), non-participation 0.098 (0.133), wages +0.227 (0.242), all insignificant at 5% versus significant in the original specification); these values are printed in the appendix and the paper states its focus on the primary manufacturing-employment outcome, so this was not counted as a flaw in the targeted claims.",
        "Checked Appendix Table C3 period-specific signs (1990s -0.491, 2000s -0.225 for manufacturing employment) and Appendix Table C5: chi-squared survival probability for 10.92 on 7 degrees of freedom is 0.142 as reported, and the effective first-stage F of 15.10 exceeds the stated heuristic threshold of 10.",
        "Checked Figure C1: reduced-form slope -1.52e-3 divided by first-stage slope 5.71e-3 equals -0.266, matching the Table 4 column 3 estimate -0.267 up to rounding of the printed slopes.",
        "Triaged the sole deterministic forensics flag (percentage column in the Monte-Carlo appendix table summing to 57.1%): dismissed as a false positive because the entries are simulated 5% rejection rates, which need not sum to 100%; this table is also outside the assigned empirical-application scope.",
        "Confirmed no replication files are present in the workspace, so the audit was limited to internal consistency of the reported shocks, shares, tables and text rather than re-estimation.",
    ],
}

out_path = root/"analysis/pkt_dd249c19361a_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("wrote", out_path)
