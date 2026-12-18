import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_799a5f057d0d/data/papers/10_1186_s12874_018_0594_7_b9128e4763")
def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], capture_output=True, text=True, check=True).stdout
    return code, out

s1, o1 = script_and_stdout("check_t1.py")
s2, o2 = script_and_stdout("check_t2.py")
s3, o3 = script_and_stdout("check_t3.py")
s4, o4 = script_and_stdout("check_t4.py")
s5, o5 = script_and_stdout("check_t5.py")

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
  {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Text says fourteen articles gave two justifications, Table 2 shows fifteen",
    "summary": "The Results text states that fourteen studies (25%) provided two justifications, but Table 2 lists 2, 8 and 5 such articles in the three journals, totalling 15, and 15 of 60 is 25%. Using fourteen would give only 59 justifying articles and 81 justifications in total, contradicting the paper's own totals of 60 articles and 83 justifications. The tables themselves agree with each other, so this is a localized text error that does not change the main findings.",
    "headline": "The text undercounts by one the articles giving two justifications.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "neutral",
    "anchors": [
      anchor("fourteen studies (25%) provided two distinct justifications", "Results - Sample size justifications"),
      anchor("| Two justifications | 2 | 8 | 5 | 15 (25%) |", "Table 2", "table")
    ],
    "math_or_logic_trace": "Table 2 two-justification row: 2+8+5=15. Articles with the text number: 42+14+1+2=59, not the reported 60; with 15: 42+15+1+2=60. 14/60=23.3%, whereas 15/60=25.0%. Justifications with fourteen: 42+28+3+8=81, not 83; with 15: 42+30+3+8=83, matching Table 3.",
    "verification_script": s1,
    "verification_stdout": o1,
    "related_flag_ids": []
  },
  {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Reported odds ratios for justifying by journal are overstated",
    "summary": "From the paper's own Table 2 counts, the odds of providing a justification are 26/27 in BJHP and 10/11 in BMJ, versus 24/116 in SHI. These give odds ratios of 4.65 for BJHP versus SHI and 4.39 for BMJ versus SHI, which round to 4.7 and 4.4, not the reported 4.8 and 4.5. The journal association itself is correctly reported and highly significant, so only the stated magnitude of the odds ratios is slightly exaggerated.",
    "headline": "Both reported journal odds ratios are a little too high.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      anchor("the odds of providing a justification were 4.8 times", "Results - Sample size justifications"),
      anchor("higher than if published in the SHI. Similarly if published in the BMJ, the odds of a study justifying its sample size were 4.5 times higher than in the SHI.", "Results - Sample size justifications"),
      anchor("| Total N of ‘justifying’ articles | 10 | 26 | 24 | 60 |", "Table 2", "table"),
      anchor("| (out of eligible articles) | (21) | (53) | (140) | (214) |", "Table 2", "table")
    ],
    "math_or_logic_trace": "BJHP odds 26/27=0.9630; BMJ odds 10/11=0.9091; SHI odds 24/116=0.2069. Odds ratio BJHP vs SHI = 0.9630/0.2069 = 4.6543, rounds to 4.7 not 4.8. Odds ratio BMJ vs SHI = 0.9091/0.2069 = 4.3939, rounds to 4.4 not 4.5.",
    "verification_script": s2,
    "verification_stdout": o2,
    "related_flag_ids": []
  },
  {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Percentages for rare justification types are understated",
    "summary": "Table 3 totals 83 justifications. The text gives 3.5% for the category used 3 times and 2.3% for categories used 2 times, but 3/83 is 3.6% and 2/83 is 2.4% to one decimal place. The underlying counts and the ranking of justification types are correct; only these two small percentages are each 0.1 percentage point too low.",
    "headline": "Two rare justification percentages are slightly understated.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "neutral",
    "anchors": [
      anchor("subject matter under investigation (3.5% of all justifications) were used by 2 BMJ articles as guidance and a", "Results - In line with existing research"),
      anchor("volume of data collected (2.3% of all justifications) to", "Results - Richness and volume of data"),
      anchor("(2.3% of all justifications) that the study adopted was another justification used by 2 BMJ papers (BMJ16; BMJ08", "Results - Meet research design requirements"),
      anchor("|  | Total | 17 | 37 | 29 | 83 |", "Table 3", "table")
    ],
    "math_or_logic_trace": "83 justifications in total (Table 3 total row). 3/83*100=3.6145% rounds to 3.6%, not 3.5%. 2/83*100=2.4096% rounds to 2.4%, not 2.3%.",
    "verification_script": s3,
    "verification_stdout": o3,
    "related_flag_ids": []
  },
  {
    "violation_type": "impossible_statistic",
    "severity": "low",
    "title": "BJHP mean ranks cannot both match the reported U statistic",
    "summary": "For BJHP the paper reports 26 justifying and 27 non-justifying articles, U=237.000, and mean ranks of 31.3 and 22.7. Those values cannot all be correct roundings: U=237 implies rank sums of 816 and 615, hence mean ranks of 31.4 and 22.8, and even the top of the rounding ranges for the reported means sums to less than the required total rank sum of 1431. The U value and the p<.05 conclusion are themselves consistent, so only the two reported mean ranks appear truncated or misreported by 0.1.",
    "headline": "The reported BJHP mean ranks are each 0.1 too low for the reported test statistic.",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "neutral",
    "anchors": [
      anchor("‘justifying’ articles (Mean rank = 31.3) had significantly", "Results - Sample size justifications, BJHP Mann-Whitney test"),
      anchor("rank = 22.7; U = 237.000, p < .05).", "Results - Sample size justifications, BJHP Mann-Whitney test")
    ],
    "math_or_logic_trace": "Total rank sum for 53 articles is 53*54/2=1431. With n1=26, n2=27 and smaller U=237, the other U is 26*27-237=465. Rank sums are 465+26*27/2=816 (justifying, mean 816/26=31.3846 rounds to 31.4) and 237+27*28/2=615 (non-justifying, mean 615/27=22.7778 rounds to 22.8). Reported means give 26*31.3+27*22.7=1426.7, and their maximum rounded values give only 1429.35<1431.",
    "verification_script": s4,
    "verification_stdout": o4,
    "related_flag_ids": []
  },
  {
    "violation_type": "multiple_comparisons",
    "severity": "low",
    "title": "Marginal BJHP result is reported without accounting for three journal tests",
    "summary": "The paper reports a within-journal Mann-Whitney test of justifying versus non-justifying sample sizes for each of the three journals. Only the BJHP test is described as significant, at p<.05, and its U value corresponds to an unadjusted two-sided p of about 0.043. Correcting simply for the three journal tests gives an adjusted p of about 0.13, so the BJHP-specific claim should be treated as exploratory. The paper's overall finding of no association across all journals is unaffected.",
    "headline": "The one significant within-journal result is marginal once the three journal tests are counted together.",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
      anchor("did not differ significantly from each other. In the BJHP,", "Results - Sample size justifications, within-journal tests"),
      anchor("rank = 22.7; U = 237.000, p < .05).", "Results - Sample size justifications, BJHP Mann-Whitney test")
    ],
    "math_or_logic_trace": "BJHP: n1=26, n2=27, U=237. Mean U=351, SD=sqrt(26*27*54/12)=56.205, z=2.028, unadjusted two-sided normal p=0.0425. Three within-journal tests (BMJ, BJHP, SHI) were performed, so Bonferroni-adjusted p=3*0.0425=0.1276 and the per-test threshold for familywise 0.05 is 0.05/3=0.0167, which the unadjusted p exceeds.",
    "verification_script": s5,
    "verification_stdout": o5,
    "related_flag_ids": []
  }
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed the eligible-article total (21+53+140=214) and checked Table 1 means against integer-sum (GRIM) constraints and whether the reported standard deviations are feasible given each journal's minimum, maximum and mean; all passed.",
    "Recomputed all Table 2 row and column totals, the journal justification percentages (47.6%, 49.1%, 17.1% and overall 28.0%), and the total number of justifications per journal; these agree with Table 3 totals (17, 37 and 29; overall 83), apart from the Results-text count ticketed separately.",
    "Recomputed every Table 3 row and column total for the eleven justification types and checked each type's percentage of the 83 justifications; counts all sum correctly, with two small percentages ticketed separately.",
    "Recomputed the journal-by-justification chi-square from Table 2 counts: chi-square(2)=23.83, p<.001, exactly as reported, with the smallest expected count 5.89.",
    "Recomputed the overall point-biserial test: r=0.054 with N=214 gives t=0.79 and p approximately 0.43, matching the reported p=0.433 within rounding of r.",
    "Recomputed the BJHP Mann-Whitney result from U=237 with group sizes 26 and 27: unadjusted p is approximately 0.04, consistent with the reported p<.05 before any multiple-testing correction; the reported mean ranks are ticketed separately.",
    "Checked the Kruskal-Wallis pairwise claims for internal consistency with Table 1 descriptives; the omnibus and pairwise p-values cannot be recomputed from the published summary tables because no article-level dataset is provided, and no inconsistency was found in the summaries themselves.",
    "Dismissed the automated table-total flag on Table 2: the total-column value 28 is the overall percentage of justifying articles (60/214=28.0%), not a sum of the three journal percentages.",
    "Dismissed the automated sample-size flag: the value n=11 is the sample size of a quoted example study (BJHP39) in the thematic discussion, not the size of this review's own sample of 214 articles.",
    "Cross-checked the narrative article lists for saturation and the other justification types against the Table 3 journal counts where the articles are enumerated; no further count mismatch was found beyond the ticketed items.",
    "Checked the Discussion partition of justifications (saturation about 55%, pragmatic about 10%, other study-intrinsic types about 23%, remainder about 12%) against Table 3 counts of 46, 8, 19 and 10 out of 83; the partition is arithmetically coherent."
  ]
}
out = root / "analysis" / "pkt_814e9c580abe_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
print("tickets", len(tickets))
