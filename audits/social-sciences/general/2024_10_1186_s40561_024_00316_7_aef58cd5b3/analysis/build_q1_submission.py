import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_155702ccc2ab/data/papers/10_1186_s40561_024_00316_7_aef58cd5b3")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(q, location, kind="text"):
    assert q in paper, f"NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": location, "source_kind": kind}

script1 = """# Ahmad et al. (2023) as cited in the Discussion, Decision-making abilities section.
# Reported sample size and percentages (one-decimal precision), hardcoded from the paper:
# 285 students across various universities in Pakistan and China;
# 68.9% exhibiting increased laziness; 27.7% experiencing degraded decision-making.
N = 285

def possible_counts(pct):
    return [k for k in range(N + 1) if round(100 * k / N, 1) == pct]

print("68.9% possible whole-person counts from 285:", possible_counts(68.9))
print("Nearest counts to 68.9%:", [(196, round(100 * 196 / 285, 1)), (197, round(100 * 197 / 285, 1))])
print("68.9% of 285 =", 68.9 / 100 * 285)
print("27.7% possible whole-person counts from 285:", possible_counts(27.7))
"""

script2 = """# Study counts for Question 1, hardcoded from the paper.
# Results: Decision-Making 3, Critical Thinking 8, Analytical Thinking 3.
# Discussion: Decision-Making 3, Critical Thinking 6, Analytical Thinking 3.
results = {"Decision-Making": 3, "Critical Thinking": 8, "Analytical Thinking": 3}
discussion = {"Decision-Making": 3, "Critical Thinking": 6, "Analytical Thinking": 3}
# Table 2 cognitive-ability coding, author by author (Table 2 and its continuations):
table2 = {
    "Decision-Making": ["Duhaylungsod and Chavez", "Kim et al.", "Semrl et al."],
    "Critical Thinking": ["Dergaa et al.", "Gao et al.", "Koos and Wachsmann", "Lee et al.", "Malik et al.", "Marzuki et al.", "Santiago Jr et al.", "Watts et al."],
    "Analytical Thinking": ["Alrazaq et al.", "Grassini", "Pokkakillath and Suleri"],
}
print("Results total:", sum(results.values()), results)
print("Discussion total:", sum(discussion.values()), discussion)
print("Critical Thinking: Results", results["Critical Thinking"], "vs Discussion", discussion["Critical Thinking"], "difference", results["Critical Thinking"] - discussion["Critical Thinking"])
print("Table 2 Critical Thinking count:", len(table2["Critical Thinking"]), table2["Critical Thinking"])
print("Table 2 total authors coded:", sum(len(v) for v in table2.values()))
"""

script3 = """# Attributions of the 327-person Philippines faculty survey, hardcoded from the paper.
# (author team as named in that passage, sample size, country, research activity described)
records = [
    ("Santiago Jr et al. (Results, Critical thinking abilities)", 327, "Philippines", "text mining of writing assistance tools"),
    ("Santiago Jr et al. (Table 2)", 327, "Philippines", "text mining of writing assistance tools"),
    ("Abd-Alrazaq et al. (Results, Analytical thinking abilities)", 327, "Philippines", "text mining methods to uncover patterns and trends"),
]
from collections import defaultdict
by_sample = defaultdict(set)
for team, n, country, activity in records:
    by_sample[(n, country)].add(team.split(" (")[0])
    print(team, "| n =", n, "|", country, "|", activity)
for key, teams in by_sample.items():
    print("Sample", key, "is attributed to author teams:", sorted(teams), "| number of teams:", len(teams))
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

out1, out2, out3 = run(script1), run(script2), run(script3)
print(out1); print(out2); print(out3)

tickets = [
    {
        "violation_type": "grim_failure",
        "severity": "high",
        "title": "Impossible 68.9% laziness figure for a sample of 285 students",
        "headline": "A key student percentage cannot be produced by a group of 285 people",
        "impact_tier": "major",
        "claim_ids": ["C4", "C2"],
        "direction": "weakens",
        "summary": "In the Discussion, a study of 285 students in Pakistan and China is used as quantified evidence that over-reliance increased laziness in 68.9% of students and degraded decision-making in 27.7%. With exactly 285 people, a percentage given to one decimal place can only take steps of about 0.35 points: 196 students is 68.8% and 197 students is 69.1%, so 68.9% cannot arise from any whole number of students out of 285. The companion figure, 27.7%, is possible (79 students), which shows the problem is specific to the headline laziness figure. At least one of the sample size or the 68.9% value is misreported, so this quantified decision-making exemplar cannot be taken at face value.",
        "anchors": [
            anchor("285 students across various universities in Pakistan and China. This study revealed that", "Discussion, Decision-making abilities"),
            anchor("overreliance on AI dialogue systems embedded with generative models resulted in 68.9%", "Discussion, Decision-making abilities"),
            anchor("of students exhibiting increased laziness and 27.7% experiencing a degradation in decision-making abilities, attributable to AI\u2019s influence in Pakistani and Chinese societies.", "Discussion, Decision-making abilities"),
        ],
        "math_or_logic_trace": "Denominator stated in the same sentence group is N=285 and percentages are stated for one-decimal precision. Possible one-decimal percentages are round(100*k/285,1) for integer k=0..285. For 68.9% there is no integer k: k=196 gives 68.8% and k=197 gives 69.1%; 68.9% of 285 = 196.365 people. For 27.7%, k=79 gives 27.7%, so that companion figure passes. Hence sample size and laziness percentage are mutually inconsistent as reported.",
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Critical-thinking study count falls from eight in Results to six in Discussion",
        "headline": "The review gives two different counts for its largest group of studies",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The Results say eight studies examined AI in academic writing under Critical thinking abilities, while the Discussion repeats the same opening claim but says six studies. The other two groups stay at three studies each, so the implied total falls from 14 studies (3 + 8 + 3) in Results to 12 studies (3 + 6 + 3) in Discussion, with no explanation for which two studies disappeared. Table 2 itself codes eight authors under Critical Thinking, three under Decision-Making and three under Analytical Thinking, matching the Results total of 14. Readers therefore cannot tell whether six or eight studies support the critical-thinking part of the Question 1 conclusion.",
        "anchors": [
            anchor("Eight studies examined the integration of AI in academic writing, revealing its positive", "Results, Critical thinking abilities"),
            anchor("Six studies examined the integration of AI in academic writing, revealing its positive", "Discussion, Critical thinking abilities"),
            anchor("Three studies collectively highlighted the benefits and challenges of using AI dialogue", "Results, Decision-making abilities"),
            anchor("Three studies examined the use of AI dialogue systems and generative models in education and research, highlighting their potential to enhance research writing, customize learning, and provide 24/7 feedback, but caution against overdependence which may", "Results, Analytical thinking abilities"),
            anchor("| Cognitive abilities | Analytical Thinking Critical Thinking | Decision-Making | Critical Thinking Analytical Thinking |", "Table 2", "table"),
            anchor("| Cognitive abilities | Decision-Making | Critical Thinking Critical Thinking Critical Thinking | Critical Thinking | Analytical Thinking | Critical Thinking |", "Table 2 (continued)", "table"),
            anchor("| Cognitive abilities | Decision-Making | Critical Thinking |", "Table 2 (continued)", "table"),
        ],
        "math_or_logic_trace": "Results counts: Decision-Making 3 + Critical Thinking 8 + Analytical Thinking 3 = 14, matching the 14 included articles. Discussion counts with the same Decision-Making 3 and Analytical Thinking 3 but Critical Thinking 6 give 3 + 6 + 3 = 12, a drop of 2 studies (8 - 6) with no stated exclusion. The Table 2 coding author by author gives Critical Thinking for Dergaa, Gao, Koos and Wachsmann, Lee, Malik, Marzuki, Santiago Jr and Watts = 8 authors, confirming the Results count and contradicting the Discussion count of 6.",
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Santiago's 327-person Philippines survey is attributed to Abd-Alrazaq et al. in the analytical-thinking section",
        "headline": "One research team's survey of 327 people is credited to a different team",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "Table 2 and the Critical thinking section attribute a text-mining study based on responses from 327 faculty researchers in the Philippines to Santiago Jr et al. The Analytical thinking section then attributes the same kind of text-mining work, based on feedback from 327 faculty researchers in the Philippines, to Abd-Alrazaq et al. But Table 2 describes Abd-Alrazaq et al.'s study as being about generative modules in medical education, not a Philippines faculty survey using text mining. One of only three analytical-thinking exemplars is therefore built on another team's sample and activity, double-counting Santiago's survey under the wrong authors and leaving the analytical-thinking evidence misstated.",
        "anchors": [
            anchor("Santiago Jr et al. (2023) delved into text mining techniques to extract patterns and trends related to the utilization of writing assistance", "Results, Critical thinking abilities"),
            anchor("The data for this analysis is derived from the responses of 327 faculty", "Results, Critical thinking abilities"),
            anchor("researchers from various higher learning institutions in the Philippines. The introduction of these tools in specific higher education institutions may pose challenges, including concerns about over-reliance, which could potentially impede the development of", "Results, Critical thinking abilities"),
            anchor("For example, Abd-Alrazaq et al.", "Results, Analytical thinking abilities"),
            anchor("(2023) explored text mining methods to uncover patterns and trends in the use of dialogue systems of generative models for research, based on the feedback of 327 faculty", "Results, Analytical thinking abilities"),
            anchor("researchers from diverse higher education institutions in the Philippines. The results", "Results, Analytical thinking abilities"),
            anchor("Applied text mining techniques to extract patterns and trends related to using writing assistance tools in research. The data for this analysis is derived from the responses of 327 faculty researchers from various higher learning institutions in the Philippines", "Table 2 (continued), Santiago Jr et al. row", "table"),
            anchor("Alrazaq et al. (2023) Examined the impact of AI generative modules are revo- AI generative modules improve the quality of medical", "Table 2, Alrazaq et al. row", "table"),
        ],
        "math_or_logic_trace": "The same identifying combination - 327 faculty researchers, Philippines higher-learning institutions, text-mining for patterns and trends - is assigned to Santiago Jr et al. in Table 2 and in the Critical thinking section, and to Abd-Alrazaq et al. in the Analytical thinking section. Table 2 describes Alrazaq et al.'s aim as generative modules revolutionizing medical curriculum development, teaching methodologies, personalized study plans, learning materials and student assessments, with no Philippines faculty sample. A single sample of 327 cannot simultaneously be the identifying sample of two different author teams as presented, so the analytical-thinking exemplar misattributes Santiago's study.",
        "verification_script": script3,
        "verification_stdout": out3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": "Three substantive Question 1 flaws are opened above. The single forensics sample-size flag is a false alarm and is not opened as a ticket: the 285 students are Ahmad et al.'s Pakistan and China sample cited in the Discussion, while the 15 individuals are Kim et al.'s EFL learners in Results - different primary studies, not students lost from one study. The Malik percentages for 245 students and the Gao abstract percentages also pass whole-person checks (see checks_performed), so no tickets were opened for them.",
    "checks_performed": [
        "Checked the forensics sample-size flag (285 in Discussion vs 15 in Results) and dismissed it: 285 is Ahmad et al.'s sample of students in Pakistan and China in the Discussion, while 15 is Kim et al.'s EFL learners in Results - different primary studies, not attrition within one study.",
        "Tested Malik et al.'s percentages (75%, 73%, 70%, 69% and 40% concern figures for 245 undergraduate students) at whole-percent precision: each value has a possible whole-person count out of 245, so no ticket opened.",
        "Tested Gao et al.'s abstract figures (68% of ChatGPT-generated abstracts identified and 14% of authentic abstracts misclassified, from 50 source abstracts implying 50 generated and 50 authentic): 34 of 50 and 7 of 50 are exact, so no ticket opened.",
        "Recomputed Table 2 cognitive-ability coding author by author: Decision-Making 3 (Duhaylungsod and Chavez, Kim, Semrl), Critical Thinking 8 (Dergaa, Gao, Koos and Wachsmann, Lee, Malik, Marzuki, Santiago Jr, Watts), Analytical Thinking 3 (Alrazaq, Grassini, Pokkakillath and Suleri), totalling the 14 included studies, and compared these counts with Results and Discussion.",
        "Tested Ahmad et al.'s Discussion figures (68.9% and 27.7% for 285 students) at one-decimal precision: 27.7% is possible (79 students) but 68.9% is not, as detailed in the first ticket.",
        "Checked Duhaylungsod and Chavez (16 college students) and Kim et al. (15 EFL individuals) are stated as sample descriptions with no percentages to test, so no arithmetic ticket was opened for them.",
        "Cross-checked the 327 faculty researchers in the Philippines across Table 2, the Critical thinking section and the Analytical thinking section, finding the Santiago Jr et al. survey attributed to Abd-Alrazaq et al. in the last of these, as detailed in the third ticket.",
    ],
}

out = root / "analysis/pkt_3178dc30690b_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
