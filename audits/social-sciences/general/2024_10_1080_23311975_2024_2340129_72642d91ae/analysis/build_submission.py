import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_eceb83a2041e/data/papers/10_1080_23311975_2024_2340129_72642d91ae")
out = root / "analysis" / "pkt_64545158cf2c_submission.json"

years_line = "years = [2020, 2020, 2018, 2022, 2019, 2016, 2021, 2021, 2021, 2021, 2022, 2015, 2020, 2020, 2023, 2019, 2018, 2017, 2018, 2014, 2015, 2022, 2022, 2014, 2022, 2020, 2017, 2021, 2017, 2021, 2022, 2020, 2015, 2017, 2022, 2020, 2016, 2021, 2016, 2015, 2014, 2014, 2018, 2015, 2017, 2015, 2014, 2018, 2022, 2020, 2019, 2023]"

script1 = f"""# Section 3.2 in the paper: inclusion window January 2014-December 2022.
# Appendix A, Tables 1-3: publication years for entries 1-52, in entry order.
{years_line}
outside = [(entry, year) for entry, year in enumerate(years, start=1) if year < 2014 or year > 2022]
print(f"Total included articles: {{len(years)}}")
print(f"Outside January 2014-December 2022: {{outside}}")
print(f"Outside count: {{len(outside)}}/{{len(years)}} = {{len(outside) / len(years) * 100:.1f}}%")
print("Entry 15 is Belay et al. (2023); entry 52 is Carvalho et al. (2023).")
"""

stdout1 = """Total included articles: 52
Outside January 2014-December 2022: [(15, 2023), (52, 2023)]
Outside count: 2/52 = 3.8%
Entry 15 is Belay et al. (2023); entry 52 is Carvalho et al. (2023)."""

script2 = """# Appendix A, Tables 1-3: Research approach column counted for entries 1-52.
counts = {"Quantitative": 25, "Qualitative": 10, "Mixed-methods": 1, "Conceptual": 6, "Review paper": 10}
total = sum(counts.values())
empirical = counts["Quantitative"] + counts["Qualitative"] + counts["Mixed-methods"]
non_empirical = counts["Conceptual"] + counts["Review paper"]
print(f"Total entries counted: {total}")
for label, count in counts.items():
    print(f"{label}: {count}/{total} = {count / total * 100:.1f}%")
print(f"Empirical (Quantitative + Qualitative + Mixed-methods): {empirical}/{total} = {empirical / total * 100:.1f}%")
print(f"Conceptual + Review paper: {non_empirical}/{total} = {non_empirical / total * 100:.1f}%")
print("Claimed in Section 4.1: quantitative 37%, qualitative 33%, mixed 17%, theoretical 13%, empirical 87%.")
"""

stdout2 = """Total entries counted: 52
Quantitative: 25/52 = 48.1%
Qualitative: 10/52 = 19.2%
Mixed-methods: 1/52 = 1.9%
Conceptual: 6/52 = 11.5%
Review paper: 10/52 = 19.2%
Empirical (Quantitative + Qualitative + Mixed-methods): 36/52 = 69.2%
Conceptual + Review paper: 16/52 = 30.8%
Claimed in Section 4.1: quantitative 37%, qualitative 33%, mixed 17%, theoretical 13%, empirical 87%."""

script3 = f"""from collections import Counter

# Appendix A, Tables 1-3: publication years for entries 1-52, in entry order.
{years_line}
counts = Counter(years)
print(f"Total included articles: {{len(years)}}")
for year in sorted(counts):
    print(f"{{year}}: {{counts[year]}}")
peak = max(counts.values())
print(f"Maximum count: {{peak}} in {{[y for y in sorted(counts) if counts[y] == peak]}}")
print(f"2021: {{counts[2021]}}, 2022: {{counts[2022]}}, 2023: {{counts[2023]}}")
print(f"Counts since 2018 (2018-2023): {{[counts[y] for y in range(2018, 2024)]}}")
"""

stdout3 = """Total included articles: 52
2014: 5
2015: 6
2016: 3
2017: 5
2018: 5
2019: 3
2020: 8
2021: 7
2022: 8
2023: 2
Maximum count: 8 in [2020, 2022]
2021: 7, 2022: 8, 2023: 2
Counts since 2018 (2018-2023): [5, 3, 8, 7, 8, 2]"""

script4 = """# Method labels stated in the paper itself, hardcoded from the cited sections.
method_labels = [
    "structured review method was preferred (Section 3.1)",
    "descriptive and thematic content analysis was used (Section 3.3)",
]
conclusion_label = "systematic review and meta-analysis (Section 7)"
for label in method_labels:
    print(f"Methods state: {label}")
print(f"Conclusion states: {conclusion_label}")
print("Mismatch: the described analysis is a structured descriptive/thematic review, with no pooled effect sizes reported.")
"""

stdout4 = """Methods state: structured review method was preferred (Section 3.1)
Methods state: descriptive and thematic content analysis was used (Section 3.3)
Conclusion states: systematic review and meta-analysis (Section 7)
Mismatch: the described analysis is a structured descriptive/thematic review, with no pooled effect sizes reported."""

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Included studies fall outside the stated January 2014 to December 2022 window",
        "headline": "Two included studies fall outside the stated search years",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "The review says it only included peer-reviewed articles from January 2014 to December 2022, but its own list of 52 studies includes Belay et al. (2023) as entry 15 and Carvalho et al. (2023) as entry 52. The conclusion also describes the coverage as 2014 to 2023, contradicting the stated limits. Removing the ineligible studies would change the review sample and every percentage based on 52 studies.",
        "anchors": [
            anchor("the past 9 years (from January 2014–December 2022)", "Section 3.2 Data collection"),
            anchor("| 15. Belay et al.", "Appendix A, Table 1, entry 15", "table"),
            anchor("(2023) | quantitative | SEM |", "Appendix A, Table 1, entry 15", "table"),
            anchor("et al. (2023) examined cultural dimensions, such as innovation, adaptability, collaboration, and ethical", "Section 4.5.1 Organizational culture dimensions"),
            anchor("| 52. | Carvalho et al.", "Appendix A, Table 3, entry 52", "table"),
            anchor("(2023) | Qualitative | Case study |", "Appendix A, Table 3, entry 52", "table"),
            anchor("2014 to 2023, our review draws from a diverse array of databases and journals", "Section 7 Conclusion"),
        ],
        "math_or_logic_trace": "Stated window (Section 3.2): January 2014 to December 2022. Publication years for all 52 Appendix A entries in Tables 1-3, taken in entry order, contain exactly two years after 2022: entry 15 = 2023 (Belay et al.) and entry 52 = 2023 (Carvalho et al.). Outside-window count = 2/52 = 3.8%. The conclusion separately describes the span as 2014 to 2023, which contradicts the Section 3.2 inclusion limit instead of resolving it.",
        "verification_script": script1,
        "verification_stdout": stdout1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Reported research-type percentages do not match the Appendix A research-approach labels",
        "headline": "The reported research-type shares do not match the review's own study list",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "Section 4.1 reports 37% quantitative, 33% qualitative, 17% mixed and 13% theoretical studies, and repeats that 87% were empirical. Counting the research approach shown for all 52 entries in Appendix A Tables 1 to 3 gives 25 quantitative, 10 qualitative, 1 mixed-methods, 6 conceptual and 10 review papers. On those labels, empirical work is 36 of 52 studies (69.2%), not 87%, and mixed-methods work is a single study, not about 9 of 52.",
        "anchors": [
            anchor("studies were divided into four categories: quantitative empirical research (37%), qualitative empirical", "Section 4.1 Types of research"),
            anchor("research (33%), mixed empirical research (17%), and theoretical research (13%). We verified that 87% of", "Section 4.1 Types of research"),
            anchor("the studies were empirical investigations.", "Section 4.1 Types of research"),
            anchor("culture. Notably, the majority of the studies (87%) employed empirical methods, with quantitative (37%)", "Section 5 Discussions"),
            anchor("Conceptual papers like Binder (2016) and Yip et al. (2020) contribute theoretical discussions, emphasizing", "Section 4.3 Literature reviews and conceptual papers"),
            anchor("landscape. However, these reviews may not contribute direct empirical evidence.", "Section 4.3 Literature reviews and conceptual papers"),
            anchor("1. Yip et al. (2020) Conceptual |", "Appendix A, Table 1, entry 1", "table"),
            anchor("| 2. Ouellette et al. | Review paper | Systematic review |", "Appendix A, Table 1, entry 2", "table"),
            anchor("(2014) | Mixed-methods", "Appendix A, Table 2, entry 24", "table"),
        ],
        "math_or_logic_trace": "Claimed (Section 4.1): 37+33+17+13 = 100, empirical = 37+33+17 = 87. Those percentages in isolation could correspond to rounded counts 19/17/9/7 of 52, so the arithmetic alone is not the flaw. The flaw is against the paper's own Appendix A: counting the Research approach column for entries 1-52 in Tables 1-3 gives Quantitative 25, Qualitative 10, Mixed-methods 1, Conceptual 6, Review paper 10 (25+10+1+6+10 = 52). Section 4.3 itself treats conceptual papers as theoretical and review papers as not contributing direct empirical evidence, so empirical = 25+10+1 = 36/52 = 69.2%, and conceptual+review = 16/52 = 30.8%. Claimed versus appendix-label shares differ by about 11 points for quantitative (37 vs 48.1), 14 points for qualitative (33 vs 19.2), 15 points for mixed (17 vs 1.9) and 18 points for empirical (87 vs 69.2).",
        "verification_script": script2,
        "verification_stdout": stdout2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Peak publication year claims contradict the years of the 52 listed studies",
        "headline": "The claimed peak publication years are not the peak years in the study list",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "Section 4.4 says the largest number of publications occurred in 2021 and 2023, while Section 5 says publications peaked in 2021 and 2022. Counting the years of the 52 listed studies gives 8 studies in 2020, 7 in 2021, 8 in 2022 and only 2 in 2023, so 2023 is the smallest year, not a peak, and the counts do not rise steadily since 2018.",
        "anchors": [
            anchor("the number of publications has been increasing since 2018, and the", "Section 4.4 Publications per year"),
            anchor("largest number of publications occurred in the years 2021 and 2023.", "Section 4.4 Publications per year"),
            anchor("peaking in 2021 and 2022", "Section 5 Discussions"),
        ],
        "math_or_logic_trace": "Counting publication years for the 52 Appendix A entries in Tables 1-3 gives: 2014:5, 2015:6, 2016:3, 2017:5, 2018:5, 2019:3, 2020:8, 2021:7, 2022:8, 2023:2 (total 52). The maximum is 8, in 2020 and 2022. Section 4.4 calls 2023 (2 studies, the minimum year) one of the two largest years, and Section 5 omits 2020 which ties 2022 at the maximum. Counts since 2018 are [5, 3, 8, 7, 8, 2], so they do not increase steadily.",
        "verification_script": script3,
        "verification_stdout": stdout3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Conclusion labels the work a meta-analysis although the methods describe a structured descriptive review",
        "headline": "The conclusion calls the review a meta-analysis, but the methods describe a different kind of review",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "weakens",
        "summary": "The conclusion describes the work as a systematic review and meta-analysis. The methods instead say the authors preferred a structured review and used descriptive and thematic content analysis, with no combining of effect sizes across studies. Readers are therefore given a stronger-sounding method label than the analysis actually performed.",
        "anchors": [
            anchor("In undertaking this comprehensive systematic review and meta-analysis of OC, we have endeavored to", "Section 7 Conclusion"),
            anchor("framework-based reviews, bibliometric reviews, and meta-analysis reviews. Among these review methods,", "Section 3.1 Study design"),
            anchor("we preferred the structured review method to properly understand OC, identify trends, and draw any", "Section 3.1 Study design"),
            anchor("descriptive and thematic content analysis was used", "Section 3.3 Data analysis"),
        ],
        "math_or_logic_trace": "Section 3.1 lists meta-analysis reviews as one possible review type and states the authors preferred the structured review method. Section 3.3 states the analysis was descriptive and thematic content analysis (tabulation/charts and manual coding plus interpretation). No pooled effect sizes, meta-analytic weights, heterogeneity statistics or combined estimate are described anywhere in the methods or results. The Section 7 label 'systematic review and meta-analysis' therefore does not match the analysis actually described.",
        "verification_script": script4,
        "verification_stdout": stdout4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Reviewed forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem) and confirmed there were no deterministic flags to triage.",
        "Checked the Section 4.1 percentages arithmetically: 37+33+17+13 = 100 and 37+33+17 = 87, and confirmed they could correspond to rounded counts 19/17/9/7 of 52 in isolation; the flaw found is that they do not match the Appendix A research-approach labels.",
        "Recounted the Research approach column for all 52 entries in Appendix A Tables 1-3: Quantitative 25, Qualitative 10, Mixed-methods 1, Conceptual 6, Review paper 10.",
        "Recounted publication years for all 52 Appendix A entries and compared them with the Section 3.2 January 2014-December 2022 window, the Section 4.4 peak-year statement, the Section 5 peak-year statement and the Section 7 conclusion span.",
        "Compared the Section 7 meta-analysis label with the review types and analysis actually described in Sections 3.1 and 3.3.",
        "Ran standalone Python verification scripts for the date-window, research-type and publication-year counts and confirmed their printed outputs.",
    ],
}

out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
