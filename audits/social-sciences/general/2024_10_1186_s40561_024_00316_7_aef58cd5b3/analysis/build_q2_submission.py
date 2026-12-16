import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_155702ccc2ab/data/papers/10_1186_s40561_024_00316_7_aef58cd5b3")
TEXT = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
LINES = TEXT.splitlines()


def between(start, end):
    i = TEXT.index(start)
    j = TEXT.index(end, i) + len(end)
    quote = TEXT[i:j]
    assert quote in TEXT
    return quote


def line_quote(n):
    quote = LINES[n - 1]
    assert quote in TEXT
    return quote


def anchor(quote, location, kind="text"):
    assert quote in TEXT, quote[:120]
    return {
        "exact_quote": quote,
        "location": location,
        "source_kind": kind,
        "file_path": "parsed/paper.md",
    }


def run_script(script):
    proc = subprocess.run([sys.executable, "-c", script], text=True, capture_output=True)
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


TAGS_BLOCK = '''# Table 2 ethical-issue tags transcribed from Table 2 and its two continuations.
tags = [
    "Algorithmic bias Plagiarism Misinformation Privacy Copyright Transparency Plagiarism Bias Hallucination",
    "Plagiarism",
    "Plagiarism Bias Hallucination Plagiarism Hallucination Bias Academic Integrity",
    "Data bias",
    "Hallucination Plagiarism Transparency Hallucination Bias Plagiarism Hallucination Algorithm bias",
    "Plagiarism Hallucination Algorithm bias",
    "Plagiarism False information Bias Academic Integrity",
    "Plagiarism Incorrect information Bias Academic Integrity",
    "Plagiarism Less creative Data bias Hallucination Transparency",
    "Data bias Hallucination",
]
all_tags = " ".join(tags)
'''

privacy_script = TAGS_BLOCK + '''table2_privacy_tags = all_tags.split().count("Privacy")
claimed_brief = 8
claimed_in_depth = 2
authors = ["Alrazaq", "Dergaa", "Duhaylungsod and Chavez", "Gao", "Grassini", "Kim", "Koos and Wachsmann", "Lee", "Malik", "Marzuki", "Pokkakillath and Suleri", "Santiago Jr", "Semrl", "Watts"]
print(f"Table 2 Privacy tags: {table2_privacy_tags}")
print(f"Claimed studies briefly mentioning privacy: {claimed_brief}")
print(f"Difference (claimed - Table 2 tags): {claimed_brief - table2_privacy_tags}")
print(f"Table 2 included author entries: {len(authors)}")
print(f"Dempere in Table 2 authors: {any('Dempere' in a for a in authors)}")
print(f"Claimed in-depth privacy studies: {claimed_in_depth}")
'''

transparency_script = TAGS_BLOCK + '''table2_transparency_tags = all_tags.split().count("Transparency")
claimed_brief = 9
print(f"Table 2 Transparency tags: {table2_transparency_tags}")
print(f"Claimed studies briefly addressing transparency: {claimed_brief}")
print(f"Difference (claimed - Table 2 tags): {claimed_brief - table2_transparency_tags}")
print(f"Table 2 included studies: 14")
'''

plagiarism_script = TAGS_BLOCK + '''table2_plagiarism_tags = all_tags.split().count("Plagiarism")
claimed_studies = 3
kim_table2_tags = ["Data bias"]
print(f"Table 2 Plagiarism tags: {table2_plagiarism_tags}")
print(f"Claimed studies exploring plagiarism: {claimed_studies}")
print(f"Difference (Table 2 tags - claimed): {table2_plagiarism_tags - claimed_studies}")
print(f"Kim Table 2 tags: {kim_table2_tags}")
print(f"Kim tagged Plagiarism in Table 2: {'Plagiarism' in kim_table2_tags}")
'''

hallucination_script = TAGS_BLOCK + '''table2_hallucination_tags = all_tags.split().count("Hallucination")
claimed_studies = 3
print(f"Table 2 Hallucination tags: {table2_hallucination_tags}")
print(f"Claimed studies critically examining hallucination: {claimed_studies}")
print(f"Difference (Table 2 tags - claimed): {table2_hallucination_tags - claimed_studies}")
print(f"Table 2 included studies: 14")
'''

bias_script = TAGS_BLOCK + '''algorithmic_bias = all_tags.count("Algorithmic bias")
algorithm_bias = all_tags.count("Algorithm bias")
generic_bias = all_tags.split().count("Bias")
data_bias = all_tags.count("Data bias")
strict_total = algorithmic_bias + algorithm_bias + generic_bias
with_data_bias = strict_total + data_bias
claimed = 10
print(f"Algorithmic bias tags: {algorithmic_bias}")
print(f"Algorithm bias tags: {algorithm_bias}")
print(f"Generic Bias tags: {generic_bias}")
print(f"Strict bias total (excluding Data bias): {strict_total}")
print(f"Data bias tags: {data_bias}")
print(f"Bias total including Data bias: {with_data_bias}")
print(f"Claimed algorithmic-bias studies: {claimed}")
print(f"Claimed equals strict total: {claimed == strict_total}")
print(f"Claimed equals including-Data-bias total: {claimed == with_data_bias}")
'''

attribution_script = '''findings = [
    ("Journals neglecting plagiarism checks and influx of AI articles", "De Angelis et al. (2023) in Literature review and Discussion", "Santiago Jr et al. (2023) in Results, Question 2"),
    ("Language barriers, exclusion and unintentional plagiarism risk", "Kim et al. (2023) in Results, Question 2", "Lim et al. (2023) in Discussion"),
    ("Turnitin detecting plagiarism in fewer/less than 15% of cases", "Khalil and Er (2023) in Literature review", "Dergaa et al. (2023) in Results, Question 2"),
]
for finding, first, second in findings:
    print(f"{finding}: {first} vs {second} -> different authors")
print(f"Findings with different credited authors: {len(findings)} of {len(findings)}")
'''

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Privacy count cannot be reproduced from Table 2",
        "headline": "Privacy problem claimed in eight studies, but the review table shows only one",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "In Results Question 2 the review states that eight studies briefly mentioned privacy concerns and that only two "
            "explored them in depth, and the Discussion repeats the two-study in-depth claim. Across the 14 studies listed in "
            "Table 2, however, privacy is coded only once. The Results in-depth discussion then relies on Alrazaq et al. "
            "(listed in Table 2) and Dempere et al. (2023), who is not among the 14 Table 2 authors. Neither the brief count "
            "of eight nor the in-depth pair can be reproduced from the review's own included-study table."
        ),
        "anchors": [
            anchor(
                between("Eight studies briefly mentioned privacy concerns", "matter of privacy concerns."),
                "Results, Question 2, Privacy concerns subsection",
            ),
            anchor(line_quote(1268), "Table 2, Ethical issues of AI tags, first part", "table"),
            anchor(line_quote(1276), "Table 2 (continued), Ethical issues of AI tags", "table"),
            anchor(line_quote(1286), "Table 2 (continued), Ethical issues of AI tags, final part", "table"),
            anchor(
                between("Dempere et al. (2023) posited that integrating AI dialogue systems", "including privacy concerns, illegal usage of data,"),
                "Results, Question 2, Privacy concerns subsection, Dempere et al. example",
            ),
            anchor(
                between("2 studies conducted an in-depth exploration", "privacy concerns."),
                "Discussion, Privacy concerns subsection",
            ),
        ],
        "math_or_logic_trace": (
            "Table 2 privacy tags, counted over the three Table 2 parts transcribed in the verification script: 1. "
            "Claimed brief mentions: 8. Difference: 8 - 1 = 7 studies with no corresponding Table 2 privacy coding. "
            "Claimed in-depth studies: 2. Of the two Results examples, Alrazaq/Abd-Alrazaq is in the 14-author Table 2 list "
            "and Dempere is not, so at most one narrated in-depth example belongs to the included set."
        ),
        "verification_script": privacy_script,
        "verification_stdout": run_script(privacy_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Transparency count cannot be reproduced from Table 2",
        "headline": "Transparency claimed in nine studies, but the review table shows only three",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Both Results Question 2 and the Discussion state that nine studies briefly address transparency concerns, with "
            "only a few undertaking in-depth analysis. Table 2 codes Transparency for only three of its 14 included studies. "
            "The in-depth examples named in Results, Dergaa et al. and Koos and Wachsmann, are coded in Table 2, but the "
            "claimed brief count of nine exceeds the total number of transparency-coded studies by six, so the brief-versus-"
            "in-depth split cannot be derived from the review's own table."
        ),
        "anchors": [
            anchor(
                between("Nine studies briefly address transparency concerns", "only a few undertake in-depth analysis."),
                "Results, Question 2, Transparency concerns subsection",
            ),
            anchor(
                between("Nine studies briefly address transparency concerns within dialogue systems; however,", "only a few undertake in-depth analysis."),
                "Discussion, Transparency concerns subsection",
            ),
            anchor(line_quote(1268), "Table 2, Ethical issues of AI tags, first part", "table"),
            anchor(line_quote(1276), "Table 2 (continued), Ethical issues of AI tags", "table"),
            anchor(line_quote(1286), "Table 2 (continued), Ethical issues of AI tags, final part", "table"),
        ],
        "math_or_logic_trace": (
            "Table 2 Transparency tags over the three Table 2 parts: 3 (one in the first part, one in the Koos and Wachsmann / "
            "Lee / Malik group in the continuation, and one for Semrl et al. in the final part). Claimed brief studies: 9. "
            "Difference: 9 - 3 = 6. A claim of nine briefly-addressing studies cannot be supported by three coded studies."
        ),
        "verification_script": transparency_script,
        "verification_stdout": run_script(transparency_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Plagiarism count conflicts with Table 2 coding",
        "headline": "Plagiarism said to involve three studies, but the review table tags eleven",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Results Question 2 states that three studies explored plagiarism and discusses Kim et al., Santiago Jr et al. and "
            "Dergaa et al. Table 2, however, codes Plagiarism for 11 of its 14 included studies. The lead Results example, "
            "Kim et al., is coded in Table 2 only for Data bias, with no Plagiarism coding, so even the narrated trio does not "
            "match the table. The Discussion repeats a three-study plagiarism claim while naming different studies, which is "
            "addressed separately."
        ),
        "anchors": [
            anchor(
                between("Three studies explored the academic challenges", "concerns about plagiarism and the integrity of academic publications."),
                "Results, Question 2, Plagiarism subsection",
            ),
            anchor(
                between("Kim et al. (2023)\nargue that a significant challenge", "like unintentional plagiarism."),
                "Results, Question 2, Plagiarism subsection, Kim et al. example",
            ),
            anchor(line_quote(1268), "Table 2, Ethical issues of AI tags, first part", "table"),
            anchor(line_quote(1276), "Table 2 (continued), Ethical issues of AI tags, including Kim et al. Data bias column", "table"),
            anchor(line_quote(1286), "Table 2 (continued), Ethical issues of AI tags, final part", "table"),
            anchor(line_quote(1281), "Table 2 (continued), Authors row showing Kim et al. column", "table"),
        ],
        "math_or_logic_trace": (
            "Plagiarism tags in Table 2 across its three parts: 5 in the first part, 5 in the continuation, and 1 in the final "
            "part, for a total of 11. Claimed studies exploring plagiarism: 3. Difference: 11 - 3 = 8 coded studies omitted "
            "from the stated count. Kim et al.'s Table 2 tags are only Data bias, so the lead narrated example contributes "
            "no Plagiarism tag."
        ),
        "verification_script": plagiarism_script,
        "verification_stdout": run_script(plagiarism_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Hallucination count conflicts with Table 2 coding",
        "headline": "Hallucination said to involve three studies, but the review table tags nine",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Results Question 2 states that three studies critically examined hallucination, naming Gao et al., Lee et al. and "
            "Watts et al. Table 2 codes Hallucination for nine of its 14 included studies. Unlike the privacy and transparency "
            "subsections, the hallucination subsection gives no brief-versus-in-depth split that could reconcile three with "
            "nine, and Results elsewhere also describes hallucination concerns for Marzuki et al. and Semrl et al., outside the "
            "named trio. The stated three-study count therefore does not match the review's own coding."
        ),
        "anchors": [
            anchor(
                between("Three studies critically examined the capabilities", "the potential and the limitations of AI in academic and professional domains."),
                "Results, Question 2, AI hallucination subsection",
            ),
            anchor(
                between("The study also reported ethical concerns related to plagiarism, hallucination, and algorithm bias.", "The study also reported ethical concerns related to plagiarism, hallucination, and algorithm bias."),
                "Results, Critical thinking abilities, Marzuki et al. paragraph",
            ),
            anchor(
                between("Additional challenges identified in the study include limited creativity, data bias issues, AI", "hallucinations (inaccurate or misleading information generated by the AI), and concerns"),
                "Results, Decision-making abilities, Semrl et al. paragraph",
            ),
            anchor(line_quote(1268), "Table 2, Ethical issues of AI tags, first part", "table"),
            anchor(line_quote(1276), "Table 2 (continued), Ethical issues of AI tags", "table"),
            anchor(line_quote(1286), "Table 2 (continued), Ethical issues of AI tags, final part", "table"),
        ],
        "math_or_logic_trace": (
            "Hallucination tags in Table 2: 3 in the first part, 4 in the continuation, and 2 in the final part, for a total "
            "of 9. Claimed critically examining studies: 3. Difference: 9 - 3 = 6 coded studies not accounted for by the "
            "stated count, and no brief/in-depth reconciliation is provided for hallucination."
        ),
        "verification_script": hallucination_script,
        "verification_stdout": run_script(hallucination_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Algorithmic-bias count matches neither Table 2 coding",
        "headline": "Ten bias studies claimed, but the table coding adds up to nine or twelve",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Results Question 2 and the Discussion both claim that ten studies identified algorithmic bias. Table 2 contains "
            "one Algorithmic bias tag, two Algorithm bias tags and six generic Bias tags, totalling nine, plus three Data bias "
            "tags. Counting Data bias authors gives twelve, a category the Results subsection itself invokes by placing Kim et "
            "al., coded only for Data bias in Table 2, under the Algorithmic bias heading. The claimed ten matches neither "
            "total and no coding rule or study list reconciles it. The qualitative presence of bias is unaffected, so this "
            "count error is minor."
        ),
        "anchors": [
            anchor(
                between("Algorithmic bias\nTen studies identified instances of algorithmic bias", "within their research."),
                "Results, Question 2, Algorithmic bias subsection",
            ),
            anchor(
                between("Algorithmic bias\nTen studies identified instances of algorithmic bias", "within their research."),
                "Discussion, Algorithmic bias subsection",
            ),
            anchor(
                between("Similarly, Kim et al. (2023) argued that the choices design made in the development", "inadvertently biased."),
                "Results, Question 2, Algorithmic bias subsection, Kim et al. example",
            ),
            anchor(line_quote(1268), "Table 2, Ethical issues of AI tags, first part", "table"),
            anchor(line_quote(1276), "Table 2 (continued), Ethical issues of AI tags", "table"),
            anchor(line_quote(1286), "Table 2 (continued), Ethical issues of AI tags, final part", "table"),
        ],
        "math_or_logic_trace": (
            "Bias-family tags in Table 2: Algorithmic bias 1 + Algorithm bias 2 + generic Bias 6 = 9 excluding Data bias. "
            "Adding Data bias 3 gives 12. Claimed: 10. Ten equals neither 9 nor 12, so the count is irreconcilable under "
            "either coding."
        ),
        "verification_script": bias_script,
        "verification_stdout": run_script(bias_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Plagiarism findings are credited to different authors in different sections",
        "headline": "Same plagiarism findings are credited to different authors in different sections",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Three plagiarism findings change authors between sections. The finding that journals neglecting plagiarism checks "
            "may see an influx of AI-generated articles is credited to De Angelis et al. in the Literature review and Discussion "
            "but to Santiago Jr et al. in Results Question 2; Table 2 describes Santiago Jr et al.'s included study as a "
            "Philippines faculty text-mining survey, not that journals finding. The language-barriers and unintentional-"
            "plagiarism argument is credited to Kim et al. in Results but to Lim et al. in the Discussion. The claim that "
            "Turnitin detected plagiarism in under 15% of cases is credited to Khalil and Er in the Literature review but to "
            "Dergaa et al. in Results. The Results plagiarism trio is therefore built from findings the review itself elsewhere "
            "attributes to other authors."
        ),
        "anchors": [
            anchor(
                between("De Angelis et al. (2023) found that the rise of journals", "within the scientific realm."),
                "Literature review, plagiarism and journals paragraph",
            ),
            anchor(
                between("Santiago Jr et al. (2023) found that the rise of journals", "within the scientific realm."),
                "Results, Question 2, Plagiarism subsection, Santiago Jr et al. example",
            ),
            anchor(
                between("Kim et al. (2023)\nargue that a significant challenge", "like unintentional plagiarism."),
                "Results, Question 2, Plagiarism subsection, Kim et al. example",
            ),
            anchor(
                between("Lim et al. (2023) argue that", "like unintentional plagiarism."),
                "Discussion, Plagiarism subsection, Lim et al. example",
            ),
            anchor(
                between("Khalil and Er (2023) have reported", "less than 15% of cases."),
                "Literature review, plagiarism detection tools paragraph",
            ),
            anchor(
                between("Dergaa et al. (2023) claimed that renowned plagiarism", "15% of cases, raising fears about students potentially leveraging the platform for academic tasks."),
                "Results, Question 2, Plagiarism subsection, Dergaa et al. example",
            ),
        ],
        "math_or_logic_trace": (
            "Finding-by-finding author mapping: journals finding = De Angelis et al. versus Santiago Jr et al.; language-"
            "barriers finding = Kim et al. versus Lim et al.; under-15% detection finding = Khalil and Er versus Dergaa et al. "
            "All three findings have two different credited authors in different sections: 3 of 3 mismatched."
        ),
        "verification_script": attribution_script,
        "verification_stdout": run_script(attribution_script),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recounted Table 2 ethical-issue tags across all three Table 2 parts for hallucination, bias variants, plagiarism, privacy and transparency, and compared each total with the study counts stated in Results Question 2.",
        "Compared the Results Question 2 counts and named examples with the matching Discussion subsections for AI hallucination, algorithmic bias, plagiarism, privacy concerns and transparency concerns.",
        "Checked whether studies named as in-depth or lead examples in Question 2 appear among the 14 author entries listed in Table 2.",
        "Traced three plagiarism findings credited to different authors in the Literature review, Results and Discussion, comparing the wording and the Table 2 description of the cited included study.",
        "Checked the automated sample-size flag and dismissed it as a false positive: the 285-student study quoted in the Discussion and the 15-person study in Results are different primary studies, not attrition in one study.",
        "Confirmed that the five issue headings named for Question 2 match Figure 3, while the numerical study counts supporting them do not match Table 2.",
        "Ran standalone recount scripts for every numerical ticket and confirmed the printed totals before submitting.",
    ],
}

out = ROOT / "analysis/pkt_b2e5f933e08a_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
for ticket in tickets:
    for a in ticket["anchors"]:
        assert a["exact_quote"] in TEXT
print("all anchors verbatim in paper text")
