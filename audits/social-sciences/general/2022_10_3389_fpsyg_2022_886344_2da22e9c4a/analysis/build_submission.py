import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_ad937075006a/data/papers/10_3389_fpsyg_2022_886344_2da22e9c4a")

def script_and_stdout(rel):
    p = root / rel
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True).stdout
    return code, out.rstrip("\n")

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

s1, o1 = script_and_stdout("analysis/verify_gender_letters.py")
s2, o2 = script_and_stdout("analysis/verify_year_letters.py")
s3, o3 = script_and_stdout("analysis/verify_covid_year_chi.py")
s4, o4 = script_and_stdout("analysis/verify_race_pooled.py")

tickets = [
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Gender claims exceed the paper's own pairwise tests",
        "headline": "Non-binary students are presented as worse than both men and women on stress and well-being, but the follow-up tests only separate them from men on well-being.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "The abstract and discussion present non-binary students as having the lowest well-being and highest academic stress "
            "compared with gender-conforming students, and state that women and non-binary students reported higher academic stress "
            "than men on the PAS. The paper's own follow-up results are narrower: for SWEMWBS by gender women were intermediate and "
            "not significantly different from either men or non-binary students, Figure 2 letters (shown for SWEMWBS only) separate "
            "only men from non-binary students (Female AB, Male A, Nonbinary B), and the text states there were only two significant "
            "Tukey instances in total. So non-binary versus women on well-being is not established, women versus men on well-being is "
            "not established, and no PAS gender pair is among the significant instances. The descriptive ordering of group averages is "
            "presented as an established pattern against all comparison groups."
        ),
        "anchors": [
            anchor("SWEMWBS scores revealed the lowest mental health and", "Abstract"),
            anchor("highest academic stress in non-binary individuals, and the opposite trend was observed", "Abstract"),
            anchor("higher academic stress than men, as indicated by PAS scores. The same pattern held", "Abstract"),
            anchor("non-binary students, in comparison to gender-conforming students,", "Discussion, paragraph on gender effects"),
            anchor("reported the highest stress levels and worst psychological well-being. Although there is a paucity of research examining the", "Discussion, paragraph on gender effects"),
            anchor("between men (high) and non-binary individuals (low) and not", "Results, Tukey post-hoc paragraph"),
            anchor("significantly different from either group (Figure 2). Second-year", "Results, Tukey post-hoc paragraph"),
            anchor("Different letters for SWEMWBS scores indicate different statistical groupings", "Figure 2 caption"),
            anchor("there were only two instances in which Tukey\u2019s post-hoc", "Results, Tukey post-hoc paragraph"),
        ],
        "math_or_logic_trace": (
            "1) Figure 2 letter rule (caption: different letters = different groupings at p<0.05, letters for SWEMWBS only): "
            "Female=AB, Male=A, Nonbinary=B. Shared letters mean not significant, so Female-Male share A (not significant) and "
            "Female-Nonbinary share B (not significant); only Male-Nonbinary are disjoint (significant). "
            "2) Results text confirms women were not significantly different from either group on SWEMWBS. "
            "3) Because Figure 2 shows no PAS letters and the text caps the total at only two significant Tukey instances "
            "(the other being the PAS year contrast in Figure 4), no PAS gender pairwise difference is reported significant, "
            "contradicting the abstract sentence that women and non-binary students reported higher academic stress than men as a "
            "tested finding and the discussion claim of highest stress/worst well-being versus gender-conforming students collectively."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Second-year claims exceed the paper's own pairwise tests",
        "headline": "Second-year students are called the most distressed and least well group overall, but the tests do not separate them from third- or fourth-year students that way.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The discussion states that second-year students reported the most academic-related distress and the lowest psychological "
            "well-being relative to students in other years. The paper's own follow-up results do not support that blanket statement: "
            "for PAS by year, third- and fourth-year students were intermediate and not statistically different from the other two groups, "
            "Figure 4 letters (shown for PAS only) are Year1=A, Year2=B, Year3=AB, Year4=AB, so Year2 differs significantly only from Year1, "
            "not from Year3 or Year4; and Figure 4 shows no SWEMWBS letters, so no well-being pairwise difference by year is reported significant. "
            "Presenting second-year students as lowest on well-being versus all other years, and as a group needing year-targeted resources on "
            "that basis, goes beyond the reported tests."
        ),
        "anchors": [
            anchor("students, and second-year students reported higher academic", "Results, subgroup paragraph"),
            anchor("the most academic-related distress and lowest psychological", "Discussion, paragraph on year of study"),
            anchor("well-being relative to students in other years of study. We", "Discussion, paragraph on year of study"),
            anchor("first-year students had the highest scores. Third- and fourthyear students were intermediate and not statistically different", "Results, Tukey post-hoc paragraph"),
            anchor("from the other two groups (Figure 4). There were no pairwise", "Results, Tukey post-hoc paragraph"),
            anchor("Different letters for PAS scores indicate different statistical groupings", "Figure 4 caption"),
            anchor("there were only two instances in which Tukey\u2019s post-hoc", "Results, Tukey post-hoc paragraph"),
        ],
        "math_or_logic_trace": (
            "1) Figure 4 letter rule (caption: different letters = different groupings at p<0.05, letters for PAS only): "
            "Year1=A, Year2=B, Year3=AB, Year4=AB. Year2 shares B with Year3 and Year4, so Year2 vs Year3 and Year2 vs Year4 are "
            "not significant; the only disjoint PAS pair is Year1-Year2, which the Results text also states (third- and fourth-years "
            "intermediate and not statistically different from the other two groups). "
            "2) No SWEMWBS letters are shown in Figure 4 and the caption limits letters to PAS, so no SWEMWBS year pair is reported "
            "significant. "
            "3) Therefore 'most distress relative to other years' is established only against Year1, and 'lowest psychological "
            "well-being relative to other years' is not established by any reported pairwise test."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "COVID-19 year claim exceeds the reported omnibus test",
        "headline": "First-years are said to be less COVID-stressed than every other year, but they are not clearly different from fourth-years.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": (
            "From an omnibus chi-square for year of study (reported chi2 = 9.38, df = 3, p < 0.03), the paper states first-year students "
            "were less likely than other cohorts to report increased COVID-19 stress, and the discussion/conclusion describe upperclassmen "
            "as disproportionately affected. Recomputing from the Table 3 counts reproduces the omnibus test (chi2 = 9.377, p = 0.0247), "
            "but no pairwise post-hoc tests are reported in the paper. The pairwise contrasts the blanket claim requires do not all hold: "
            "Year1 vs Year4 is 71.6% vs 80.0% increased stress with chi2 = 3.301, p = 0.0692 (not significant even before any correction), "
            "and Year1 vs Year2 (p = 0.0276) does not survive a Bonferroni correction for six pairwise tests (alpha = 0.0083); only "
            "Year1 vs Year3 (p = 0.0027) survives correction. A single omnibus result cannot establish that first-years differ from every "
            "other cohort, or that upperclassmen as a group were disproportionately affected (fourth-years, at 80.0%, are below second- "
            "and third-years)."
        ),
        "anchors": [
            anchor("first-year students were less likely than other cohorts to report", "Results, COVID-19 paragraph"),
            anchor("increased stress from COVID-19 (\u03c72 = 9.38, df = 3, p < 0.03).", "Results, COVID-19 paragraph"),
            anchor("students, and upperclassmen were disproportionately affected.", "Discussion, COVID-19 paragraph"),
            anchor("TABLE 3 | Impact of COVID-19 on stress level by gender, race/ethnicity, and year", "Table 3 caption", "table"),
        ],
        "math_or_logic_trace": (
            "Table 3 counts (no-change, increased): Year1 (38,96), Year2 (43,190), Year3 (39,212), Year4 (45,180). "
            "Omnibus recomputation: chi2 = 9.377, df = 3, p = 0.0247, matching the reported 9.38/p<0.03, so the omnibus arithmetic is correct. "
            "Pairwise demands of 'less likely than other cohorts': Year1-Year2 chi2=4.851 p=0.0276; Year1-Year3 chi2=8.974 p=0.0027; "
            "Year1-Year4 chi2=3.301 p=0.0692. Year1-Year4 is not significant uncorrected, and with Bonferroni alpha=0.05/6=0.0083 only "
            "Year1-Year3 remains significant. Hence the blanket other-cohorts/upperclassmen claim is unsupported; an omnibus chi-square "
            "alone does not identify which pairs differ."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Race discussion misstates the omnibus result and the pooled percentage",
        "headline": "The race discussion says there were no significant differences and explains a 75% vs 81% gap, but the overall test was significant and the pooled gap is actually 78.4% vs 81.4%.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "Table 2 reports a significant omnibus MANOVA for race/ethnicity (Pillai's trace 0.022, F = 2.32, p = 0.02); the accurate Results "
            "statement is that no pairwise Tukey differences were found. The discussion simplifies this to 'no significant differences regarding "
            "race or ethnicity' and then speculates that lower stress ratios in non-white participants (75 vs. 81) may reflect greater resilience. "
            "Pooling all non-white groups in Table 3 gives 222/283 = 78.4% reporting increased COVID-19 stress, versus 456/560 = 81.4% for White "
            "students, not 75 vs 81, and that pooled difference is not significant (chi2 = 1.063, p = 0.303). The 75% figure does not match the pooled "
            "non-white rate under the plain meaning of non-white participants, and a resilience explanation is offered for a small, non-significant gap."
        ),
        "anchors": [
            anchor("Although this study reported no significant differences", "Discussion, race/ethnicity paragraph"),
            anchor("regarding race or ethnicity, this does not indicate that minority", "Discussion, race/ethnicity paragraph"),
            anchor("lower ratios of stress reported in non-white participants in our", "Discussion, race/ethnicity paragraph"),
            anchor("study (75 vs. 81) may be because they are more accustomed to", "Discussion, race/ethnicity paragraph"),
            anchor("differences in academic stress levels or mental well-being among", "Results, Tukey post-hoc paragraph"),
            anchor("TABLE 2 | Results of the MANOVA.", "Table 2 caption", "table"),
            anchor("0.022", "Table 2, Race/ethnicity row, Pillai's trace", "table"),
        ],
        "math_or_logic_trace": (
            "1) Omnibus: with 2 outcomes and hypothesis df=4, Pillai V=0.022 gives F=2.316 (full main-effects error df 833; df 8,1666) "
            "p=0.0180, and F=2.330 (one-way error df 838; df 8,1676) p=0.0173; both <0.05 and both round to the reported p=0.02. So the omnibus "
            "race effect is significant; only the pairwise follow-ups are non-significant, which is a[:space]different statement from 'no significant "
            "differences'. "
            "2) Table 3 pooled non-White increased stress: (50+58+60+54)/(66+78+74+65)=222/283=78.4%; White: 456/560=81.4%. The discussion's 75 vs 81 "
            "understates the pooled non-White rate by about 3.4 percentage points. "
            "3) White vs pooled non-White chi-square from Table 3 counts [[104,456],[61,222]]: chi2=1.063, df=1, p=0.303, not significant, so the "
            "resilience speculation explains a non-significant difference."
        ),
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

# Fix accidental token in trace 4 if present
tickets[3]["math_or_logic_trace"] = tickets[3]["math_or_logic_trace"].replace("is a[:space]different", "is a different")

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed the participant flow: 1,023 enrolled minus 3 non-consents, 2 non-fluent, 13 non-students, 2 out of age range and 1 outside the US (=1,002), split 906 full-time / 96 part-time, minus 96 part-time, 58 fifth-year-or-higher, 1 non-numeric age and 4 missing COVID-19 responses = 843, matching the analytic sample.",
        "Verified every Table 1 count and percentage sums to N=843 (gender 662+141+40; race/ethnicity 560+66+78+74+65; year 134+233+251+225; COVID-19 response 165+678) with percentages correct to rounding.",
        "Verified every Table 3 row total against Table 1 and checked that increased-stress counts sum to 678 and no-change counts to 165 within each of gender, race/ethnicity and year-of-study breakdowns; all Table 3 percentages correct to rounding.",
        "Recomputed all three COVID-19 chi-square tests from Table 3 counts: gender chi2=27.98 df=2 p<0.001, race/ethnicity chi2=3.41 df=4 p=0.492, year chi2=9.38 df=3 p=0.025; all match the reported statistics (the race result is printed as p<0.49 although the exact value is 0.492, a notation slip that does not change the non-significant decision, so no separate ticket was opened for it).",
        "Recomputed the pairwise COVID-19 gender contrasts from Table 3 counts (Female vs Male, Female vs Nonbinary, Male vs Nonbinary); all are significant even after Bonferroni correction for three pairs, so the gender COVID-19 claim was not ticketed.",
        "Recomputed the PAS-SWEMWBS correlation significance: r=0.53 with N=843 gives t=18.1 on 841 df, p far below 0.001, matching the reported p<0.001.",
        "Recomputed each Table 2 MANOVA effect from Pillai's trace (F and p, and partial eta squared = Pillai/2): gender, race/ethnicity and year-of-study reported F, p and partial eta squared values all reproduce within rounding under the stated main-effects model.",
        "Checked the Figure 2 and Figure 4 letter groupings and captions against every abstract, results, discussion and conclusion statement about which gender/year groups differ on PAS and SWEMWBS; the two overstatements found are ticketed, and no ticket was based on digitising bar heights because the plotted means are raw group means while the reported tests are model-based.",
        "Recomputed the pooled non-White COVID-19 increased-stress rate and the race/ethnicity omnibus MANOVA p-value from Table 2 and Table 3 values; discrepancies with the discussion wording are ticketed as minor.",
        "Reviewed forensics.json (0 flags) and claims.json and independently checked for sample-size drift, table arithmetic errors, statcheck decision errors and impossible statistics; none were found beyond the ticketed items, and the acknowledged cross-sectional/convenience-sample limitations were not ticketed as undisclosed flaws.",
    ],
}

out = root / "analysis/pkt_590b7ffa5a1d_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False), encoding="utf-8")
print("wrote", out)
for i, t in enumerate(tickets, 1):
    print(i, t["title"])
