import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_0ff1191da19b/data/papers/10_1080_01900692_2018_1498103_730cbf3638")
paper_lines = (ROOT / "parsed/paper.md").read_text(encoding="utf-8").splitlines()

def anchor(quote, location):
    # sanity: quote must be substring of the joined normalized paper text behaviour: check line-wise
    assert any(quote in line for line in paper_lines), quote
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

script1 = """# Standalone check of counts reported in the paper.
# Introduction, Literature review: final relevant set = 30 studies.
# AI applications section: 16 publications on applications.
# Challenges section: 17 studies on challenges.
total_relevant_set = 30
application_publications = 16
challenge_studies = 17
difference = challenge_studies - application_publications
overlap_if_union_equals_total = application_publications + challenge_studies - total_relevant_set
print(f"total_relevant_set={total_relevant_set}")
print(f"application_publications={application_publications}")
print(f"challenge_studies={challenge_studies}")
print(f"difference_challenges_minus_applications={difference}")
print(f"equal_in_number={application_publications == challenge_studies}")
print(f"overlap_if_union_equals_total_set={overlap_if_union_equals_total}")
"""

script2 = """# Percentages and constructs exactly as worded in the workforce substitution passage
# (Challenges of AI related to the public sector, AI society subsection).
estimates = [
    ("workers concerned about a potential job loss (PwC, Brown et al. 2018)", 100 / 3),
    ("jobs endangered (PwC, Hawksworth et al. 2017)", 100 / 3),
    ("occupations or workforce activities that could be automated and are at risk (Oxford / McKinsey)", 50.0),
    ("job elimination within 15 years, lower bound (Lever 2017)", 80.0),
    ("job elimination within 15 years, upper bound (Lever 2017)", 90.0),
]
lower = min(value for _, value in estimates)
upper = max(value for _, value in estimates)
distinct_constructs = 4  # concerned, endangered, could be automated / at risk, eliminated
for label, value in estimates:
    print(f"{label}: {value:.2f}%")
print(f"range_width_percentage_points={upper - lower:.2f}")
print(f"upper_to_lower_ratio={upper / lower:.2f}")
print(f"distinct_constructs={distinct_constructs}")
print("concern_or_automatability_is_not_realised_job_elimination")
"""

script3 = """# Reproducibility elements for the literature search, coded from the method
# description in the Introduction (Literature review of AI public sector research).
reported = [
    "three EBSCOhost databases named",
    "example keywords introduced with 'like'",
    "title and abstract search stated",
    "reference snowballing stated",
    "Google Scholar search stated",
    "14 primary-search studies and 16 additional studies counted",
]
missing = [
    "exact reproducible search strings for each database",
    "search date or date limits for the overall search",
    "full list identifying the 30 included studies",
    "eligibility and exclusion decisions per study",
    "coding rules mapping the 17 challenge studies to the four dimensions and 14 sub-challenges in Figure 1",
]
print(f"reported_method_elements={len(reported)}")
print(f"missing_reproducibility_elements={len(missing)}")
for item in missing:
    print(f"missing: {item}")
"""

def run_script(src, name):
    p = ROOT / "analysis" / name
    p.write_text(src, encoding="utf-8")
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True)
    return out.stdout.rstrip("\n")

out1 = run_script(script1, "_verify1.py")
out2 = run_script(script2, "_verify2.py")
out3 = run_script(script3, "_verify3.py")
print(out1); print("---"); print(out2); print("---"); print(out3)

tickets = [
    {
        "violation_type": "sample_size_drift",
        "severity": "low",
        "title": "Application and challenge study counts are described as equal but reported as 16 and 17",
        "headline": "The paper calls its application and challenge studies equal in number, but reports 16 of one and 17 of the other.",
        "impact_tier": "minor",
        "claim_ids": ["C4", "C2"],
        "direction": "weakens",
        "summary": "In the Introduction literature review the authors state that articles on applications and on challenges are equal in number, with only a few covering both, after reporting a final set of 30 studies. Later they report 16 publications on applications and 17 studies on challenges. Those later counts differ by one, so the equal-number description cannot hold for the same sets. If the two groups together covered the 30-study set, the overlap would be 3 studies (16 + 17 - 30); the paper does not report that overlap or any studies in neither group, so readers cannot reconcile the three numbers.",
        "anchors": [
            anchor("relevant set contained 30 articles and studies, which then were evaluated and analyzed.", "Introduction, Literature review of AI public sector research"),
            anchor("research results reveals that the articles dealing with AI applications and AI challenges are equal in number while", "Introduction, Literature review of AI public sector research"),
            anchor("only few articles address both topics.", "Introduction, Literature review of AI public sector research"),
            anchor("a set of 16 publications that address AI applications related to the public sector.", "AI applications in the public sector"),
            anchor("we could identify 17 studies", "Challenges of AI related to the public sector"),
            anchor("that address AI challenges in a public sector context.", "Challenges of AI related to the public sector"),
        ],
        "math_or_logic_trace": "Reported counts: total relevant set = 30; application publications = 16; challenge studies = 17. Difference = 17 - 16 = 1, not 0, so 16 == 17 is false and the groups are not equal in number as stated. If the two groups' union were the full 30-study set, inclusion-exclusion gives overlap = 16 + 17 - 30 = 3 studies addressing both. The paper never reports this overlap or a neither-group count, so the equal-number statement, the 16 and 17 counts, and the 30 total cannot all be reconciled from what is reported.",
        "verification_command": None,
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "medium",
        "title": "Workforce forecasts mix concern, risk, automatability and elimination before concluding large-scale unemployment",
        "headline": "Job forecasts measuring different things are treated as agreement that large-scale unemployment is apparent.",
        "impact_tier": "major",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": "The workforce substitution discussion cites more than one-third of workers concerned about job loss, about one-third of jobs endangered, about half of occupations or workforce activities that could be automated and are at risk, and 80-90% job elimination within 15 years. These are different outcomes with different denominators, ranging from workers' concern and technical automatability to actual job elimination, and spanning roughly 33% to 90%. Although the authors note the estimates vary widely and have been criticised, they then state it becomes apparent that society faces technological unemployment on a large scale. Potential automatability, perceived risk, or worker concern does not by itself establish realised large-scale job elimination on that timetable. This also sits uneasily with the Discussion limitation that the conceptual approach does not allow empirical or causal statements.",
        "anchors": [
            anchor("PwC, more than one-third of workers were concerned about a potential job loss as a consequence of automation", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("about one- third of jobs are endangered in major industrial nations", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("stating that about half of the occupations or workforce", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("activities could be automated and are thus at risk.", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("80–90%", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("automation-induced job elimination within the next 15 years (Lever, 2017).", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("Although the approaches leading to these figures have been put into perspective and have received criticism", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("it becomes apparent that AI greatly fosters the substitution of human workforce and society is", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("facing technological unemployment on a large scale.", "Challenges of AI related to the public sector, AI society: workforce substitution and transformation"),
            anchor("the conceptual deductive research approach of this study does not allow to make empirical statements or", "Discussion and conclusion, limitations"),
            anchor("to draw causal conclusions regarding AI applications and challenges.", "Discussion and conclusion, limitations"),
        ],
        "math_or_logic_trace": "The cited figures are 100/3% (=33.33%) workers concerned, 100/3% (=33.33%) jobs endangered, 50% occupations or activities that could be automated and are at risk, and 80% to 90% job elimination within 15 years. The numerical spread is 90.00 - 33.33 = 56.67 percentage points (upper/lower ratio 2.70), across four distinct constructs (concerned, endangered, could be automated/at risk, eliminated) with different denominators (workers, jobs, occupations or activities). Treating potential automatability and concern as converging proof of realised large-scale technological unemployment conflates technical potential with actual elimination, despite the authors' own note that the approaches were criticised and their Discussion statement that empirical and causal conclusions are not allowed.",
        "verification_command": None,
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Search and coding steps behind the Four-AI-Challenges Model are not reported in reproducible form",
        "headline": "Readers cannot reproduce which studies led to the four challenge categories because the search and coding details are incomplete.",
        "impact_tier": "major",
        "claim_ids": ["C4", "C2"],
        "direction": "weakens",
        "summary": "The Introduction names three EBSCOhost databases, gives keywords only as examples introduced by 'like', and mentions title and abstract searching, reference snowballing and Google Scholar searching, yielding 14 plus 16 studies. It does not provide exact database-specific search strings, a search date for the overall search, a list identifying the 30 included studies, study-by-study eligibility or exclusion decisions, or coding rules mapping the 17 challenge studies to the four dimensions and their sub-challenges in Figure 1. As a result, the derivation and completeness of the Four-AI-Challenges Model cannot be independently reproduced from the paper. The authors' Discussion caveat that the conceptual approach needs further empirical examination mitigates causal overreach but does not substitute for a reproducible record of how the categories were derived.",
        "anchors": [
            anchor("we conducted a title and abstract search in the following EBSCOhost", "Introduction, Literature review of AI public sector research"),
            anchor("databases: Academic Search Complete Business Source Complete and EconLit with Full Text.", "Introduction, Literature review of AI public sector research"),
            anchor("we used keywords like", "Introduction, Literature review of AI public sector research"),
            anchor("we screened the references of these publications by means of a snowballing", "Introduction, Literature review of AI public sector research"),
            anchor("we searched the Google Scholar database with the above-mentioned search terms.", "Introduction, Literature review of AI public sector research"),
            anchor("procedure revealed 16 additional studies, which could not be found in the primary database search.", "Introduction, Literature review of AI public sector research"),
            anchor("relevant set contained 30 articles and studies, which then were evaluated and analyzed.", "Introduction, Literature review of AI public sector research"),
            anchor("we could identify 17 studies", "Challenges of AI related to the public sector"),
            anchor("the conceptual deductive research approach of this study does not allow to make empirical statements or", "Discussion and conclusion, limitations"),
        ],
        "math_or_logic_trace": "Reported method elements: 3 named databases, example keywords ('like'), title/abstract search, snowballing, Google Scholar search, and counts 14 + 16 = 30 with a later subset of 17 challenge studies. Missing reproducibility elements needed to reconstruct that derivation: exact search strings per database, search date or date limits, the identity list for the 30 studies, per-study inclusion/exclusion decisions, and coding rules assigning the 17 studies to the 4 dimensions and 14 sub-challenges in Figure 1 (4 implementation + 3 law/regulation + 4 ethics + 3 society = 14). The standalone tally script encodes this audit: 6 reported elements versus 5 missing elements. Without those steps an independent reader cannot verify that no relevant public-sector challenge studies were missed or that sub-challenges were assigned consistently.",
        "verification_command": None,
        "verification_script": script3,
        "verification_stdout": out3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the literature-set arithmetic: 14 primary-search studies + 16 additional studies = 30, and compared the later 16 application publications and 17 challenge studies against the statement that the two groups are equal in number, including the implied overlap of 3 if their union is the 30-study set.",
        "Counted the sub-challenges named for Figure 1 (implementation 4, law and regulation 3, ethics 4, society 3; 14 total) and verified the four dimension names are consistent across the Challenges section and the Discussion.",
        "Extracted every percentage forecast in the workforce substitution passage and classified each by construct (workers concerned, jobs endangered, occupations or activities that could be automated and at risk, job elimination) and denominator before comparing them; computed the 33.33% to 90% spread.",
        "Read the Discussion limitation stating that the conceptual deductive approach does not allow empirical statements or causal conclusions, and compared that wording with the workforce conclusion stating that large-scale technological unemployment is apparent.",
        "Searched the full text for exact search strings, a search date, any list of the 30 included studies, eligibility or screening records, and coding rules linking the 17 challenge studies to the Figure 1 sub-challenges; none was reported (0 hits for search string, search date, PRISMA, inclusion criteria, exclusion criteria, screening).",
        "Checked forensics.json (9 checks run, 0 flags, so no deterministic flags to triage) and confirmed there are no replication files and no challenge evidence table beyond narrative citations and Figure 1.",
    ],
}

out_path = ROOT / "analysis/pkt_799cf4d7956b_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"WROTE {out_path}")
