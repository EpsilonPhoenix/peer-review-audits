import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_1d5bc6672869/data/papers/10_1016_j_tate_2021_103425_a793421cdf")
paper_text = (root / "parsed/paper.md").read_text(encoding="utf-8")

def script_and_stdout(fname):
    p = root / "analysis" / fname
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True).stdout
    return code, out.rstrip("\n")

def anchor(quote, location, kind):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

s_mod, o_mod = script_and_stdout("verify_c2_moderator_coverage.py")
s_ov, o_ov = script_and_stdout("verify_c2_overlap.py")
s_t4, o_t4 = script_and_stdout("verify_c2_table4_counts.py")
s_avg, o_avg = script_and_stdout("verify_c2_sample_averages.py")

tickets = [
    {
        "violation_type": "undisclosed_exclusion",
        "severity": "medium",
        "title": "Job-satisfaction moderator tests silently drop studies with missing moderator values (age: 8 of 14 studies)",
        "headline": "Tests of age and experience quietly used only 8 or 9 of the 14 studies, far fewer than the headline sample suggests",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "For job satisfaction, the paper reports that age, percentage female, experience and publication year did not moderate the link with intentions to quit, without giving a sample size for any of these tests. Table 2 shows age was reported in only 8 of the 14 studies (2,981 of 6,678 teachers), experience in 9 studies (5,056 teachers) and percentage female in 11 studies (6,032 teachers); only publication year was available for all 14. Re-running those tests on the reported subsets reproduces the paper's betas and non-significant p-values, so the subset results themselves are correct, but they are small tests using only the studies that happened to report each characteristic, and the paper never tells the reader that. Presenting them simply as tests that did not moderate overstates how much evidence there was against moderation, especially as the overall spread of effects remained large (I2 = 86.42 in Table 3).",
        "anchors": [
            anchor("Meta regression suggested that age (β = -.08, p = .81),", "Results: Moderator Analysis (Job Satisfaction)", "text"),
            anchor("percentage female (β = -.26, p = .35), experience (β = .09, p = .75), and year (β = -.24, p =", "Results: Moderator Analysis (Job Satisfaction)", "text"),
            anchor("| Conley & You (2009) | S | USA | 178 | – | – | – | -.25 |", "Table 2", "table"),
        ],
        "math_or_logic_trace": "Table 2 coding: age is non-missing in 8 studies (Bukhari 450, Chughtai 125, Eldor 423, Hoigaard 191, Jamal 420, Ladebo 165, Latif 210, Vekeman 997; N=2,981, 44.6% of 6,678); experience in 9 studies (N=5,056, 75.7%); percentage female in 11 studies (N=6,032, 90.3%); year in all 14 (100%). The script recomputes DerSimonian-Laird weighted meta-regressions of Fisher's Z on each moderator using exactly those complete-case subsets: age standardized beta=-0.08, p=0.78 (paper -0.08, p=.81); percentage female -0.25, p=0.35 (paper -0.26, p=.35); experience 0.08, p=0.75 (paper 0.09, p=.75); year -0.23, p=0.35 (paper -0.24, p=.34). Hence the reported null decisions match the subsets actually used; the flaw is that the unstated denominators are 8-11 studies rather than 14, behind a blanket 'did not moderate' statement, while Table 3 heterogeneity (QT=95.76, I2=86.42) remains unexplained by any of them.",
        "verification_script": s_mod,
        "verification_stdout": o_mod,
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "low",
        "title": "Subgroup 'no differences' claim rests on overlapping confidence intervals, with no between-group test reported",
        "headline": "Overlapping ranges were treated as proof that teacher groups do not differ",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The paper states that subgroup differences were examined by whether the 95% confidence intervals overlapped, and then reports that effects showed no differences across countries and school levels for job satisfaction. Overlap is not a test of whether two subgroup effects differ, and it cannot prove they are the same: the tertiary interval (-.65 to .05) and the mixed-level interval (-.87 to .21, based on only 2 studies in Table 4) both include zero and are very wide, so they overlap with almost everything. A direct interval for the tertiary-versus-mixed difference is wide enough to include large differences. At most, the paper could say no difference was detected; it reported no between-group test for country or school level.",
        "anchors": [
            anchor("categories can be examined by comparing the overlap between 95% confidence intervals for", "Method: Meta-Analytic Procedure", "text"),
            anchor("based on the overlap of 95% confidence intervals, subgroup analyses suggested that", "Results: Moderator Analysis (Job Satisfaction)", "text"),
            anchor("Countries = -.41 [-.55, -.26]) or domains (Tertiary= -.35[-.65, .05]; Secondary= -.38 [-.50, -", "Results: Moderator Analysis (Job Satisfaction)", "text"),
            anchor(".25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.", "Results: Moderator Analysis (Job Satisfaction)", "text"),
        ],
        "math_or_logic_trace": "The script hardcodes the Results subgroup values and the Table 4 subgroup sizes (country k=6 and 7; tertiary k=3, secondary k=5, mixed k=2). Tertiary width is 0.70 and includes zero; Mixed width is 1.08 and includes zero; the two intervals overlap over [-0.65, 0.05]. Recovering standard errors from the interval widths in Fisher's Z units (using the t critical values for df=k-1 that reproduce the printed intervals) gives SE=0.096 for tertiary and 0.061 for mixed, so the tertiary-minus-mixed difference (0.197 in Z units) has an approximate 95% interval of [-0.03, 0.42], compatible with no difference and with large differences. Overlap of two 95% intervals is neither a 5%-level test of the difference nor evidence of equality, and no between-group test is reported for country or domain. The script does not claim a significant difference exists; it shows sameness was not established.",
        "verification_script": s_ov,
        "verification_stdout": o_ov,
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Table 4 job-satisfaction subgroup counts do not sum to the Table 3 total",
        "headline": "The subgroup table adds up to only 10 of the 14 studies for school level",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "Table 3 gives the job-satisfaction total as 14 effects and 6,678 teachers. The job-satisfaction rows of Table 4 add up to 13 effects and 6,468 teachers for country (North America 6 effects / 3,624 teachers plus other countries 7 / 2,844, missing the one study whose country is shown as '-' in Table 2, Latif et al. 2017 with N=210) and to only 10 effects and 5,331 teachers for school level (secondary 5 / 2,916, tertiary 3 / 995, mixed 2 / 1,420, missing 1,347 teachers: the single primary study and the three studies whose school level is '-' in Table 2). Table 4 has no rows for these omitted categories, even though the text points readers to Table 4 for the number of effects in each subgroup. The counts shown for the listed categories are themselves correct; the flaw is that the table is incomplete and its rows do not reconcile with the Table 3 total.",
        "anchors": [
            anchor("| Job Satisfaction | 14 | 6,678 | –.40 | -.47, -.32 | 95.76* | 86.42 | 5384 | 2.71 | -0.94, 6.36 |", "Table 3", "table"),
            anchor("| North America | 6 | 3624 |", "Table 4", "table"),
            anchor("| Secondary | 5 | 2916 |", "Table 4", "table"),
            anchor("| Latif et al. (2017) | S | – | 210 | 35.00 | – | 100.00 | -.28 |", "Table 2", "table"),
        ],
        "math_or_logic_trace": "Table 3 job-satisfaction total: k=14, N=6,678. Table 4 country rows: 6+7=13 effects and 3,624+2,844=6,468 teachers, leaving 1 effect and 210 teachers missing, exactly Latif et al. (2017) in Table 2 (country '-', N=210). Table 4 domain rows: 5+3+2=10 effects and 2,916+995+1,420=5,331 teachers, leaving 4 effects and 1,347 teachers missing, exactly Ladebo (2005) primary N=165 plus Cross & Billingsley (1994) N=498, Hoigaard et al. (2012) N=191 and Li (2013) N=493 with domain '-' (165+498+191+493=1,347). The script prints both reconciliations. Per-category counts were verified against Table 2, so this is an omission/non-reconciliation flaw rather than wrong listed counts.",
        "verification_script": s_t4,
        "verification_stdout": o_t4,
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Sample averages in the text are unweighted study means, not averages over the 6,678 teachers",
        "headline": "The reported average age and percentage female average the studies equally, not the teachers",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "Immediately after giving the total of 6,678 teachers, the paper says they were on average 37.8 years old, 68.9% female and had 12.1 years of experience. Those three numbers are the simple averages of the study-level means in Table 2, giving each study equal weight regardless of its size, and each uses only the studies that reported that characteristic (age 8 of 14 studies, experience 9 of 14, percentage female 11 of 14). Weighting by the number of teachers in those same reported studies gives 38.4 years, 12.9 years of experience and 73.0% female instead. So the sentences describe an average of studies, not the average teacher in the pooled sample, and they hide how much of the sample is missing from each average.",
        "anchors": [
            anchor("total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,", "Results: Sample Characteristics (Job Satisfaction)", "text"),
            anchor("and had 12.1 years of experience.", "Results: Sample Characteristics (Job Satisfaction)", "text"),
            anchor("| Ladebo (2005) | P | Nigeria | 165 | 36.40 | 10.00 | 74.54 | -.44 |", "Table 2", "table"),
        ],
        "math_or_logic_trace": "From the Table 2 values hardcoded in the script: age, simple mean of the 8 available study means = 37.82 (paper 37.8) versus teacher-weighted mean over the same 2,981 teachers = 38.39; experience, simple mean of 9 study means = 12.15 (paper 12.1) versus weighted = 12.92; percentage female, simple mean of 11 study means = 68.91 (paper 68.9) versus weighted = 72.95 (73.0). The paper's numbers therefore match study-level unweighted means on partial subsets, while the sentence attaches them to the pooled total of 6,678 teachers ('They were on average ...'), i.e. a teacher-level claim.",
        "verification_script": s_avg,
        "verification_stdout": o_avg,
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed the Table 2 job-satisfaction total from the 14 study rows: k=14 and N=6,678, matching Table 3 and the abstract claim; no sample-size drift in the headline total.",
        "Reproduced the pooled job-satisfaction effect from Table 2 Fisher's Z values with a DerSimonian-Laird random-effects model and Hartung-Knapp interval: r+=-.40, 95% CI [-.47, -.32], QT=95.76 on 13 df, I2=86.42, matching Table 3; the main negative association (claim C2) is numerically sound and no ticket was opened on it.",
        "Leave-one-out check of the pooled job-satisfaction effect: removing any single study leaves r+ between -.38 and -.41, so no one study (including the largest, N=2,060) drives the headline result.",
        "Reproduced the Table 3 publication-bias statistics for job satisfaction from Table 2: Egger intercept 2.71 with 95% CI approximately [-0.94, 6.36] (includes zero) and Rosenthal fail-safe N of about 5,384 against the paper's own threshold of 5x14+10=80; the reported 'little evidence' decision follows from those tests as computed, and with I2=86.42% heterogeneity those tests have limited power, so no provable decision error was opened.",
        "Reproduced all job-satisfaction subgroup effects and intervals quoted in the Results (country and domain) from Table 2 with random-effects Hartung-Knapp calculations; the printed subgroup numbers are correct, which is why the subgroup tickets concern the overlap inference and Table 4 completeness rather than the point estimates.",
        "Reproduced the four job-satisfaction meta-regressions (age, percentage female, experience, year) on their complete-case subsets: standardized betas and p-values match the paper to rounding and all remain non-significant, confirming the subset denominators used in the undisclosed-exclusion ticket.",
        "Checked every Table 4 job-satisfaction category count and teacher total against Table 2: counts for listed categories (country and secondary/tertiary/mixed domain) are correct; only the omitted unclear/primary studies cause the non-reconciliation ticketed.",
        "Checked the paper's sample-characteristic counts for job satisfaction (school level 5 secondary / 3 tertiary / 1 primary / 2 mixed / 3 unclear; country 6 North America / 7 other / 1 unclear) against Table 2: counts agree, but the reported averages are unweighted study means as ticketed.",
        "Reviewed forensics.json (0 deterministic flags) and confirmed there are no replication files in the workspace to audit; all checks above were therefore recomputations from Tables 2-4 as printed in the paper.",
        "Checked the heterogeneity arithmetic for the job-satisfaction row of Table 3: QT=95.76 with df=13 gives I2=(95.76-13)/95.76=86.42%, matching the paper, and the starred QT is correctly significant.",
    ],
}

out = root / "analysis/pkt_62006f8f6717_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:70], "| stdout lines:", t["verification_stdout"].count("\n") + 1)
