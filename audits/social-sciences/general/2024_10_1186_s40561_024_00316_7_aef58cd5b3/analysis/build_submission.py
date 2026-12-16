import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_155702ccc2ab/data/papers/10_1186_s40561_024_00316_7_aef58cd5b3")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")

def script_stdout(name):
    p = root/"analysis"/name
    code = p.read_text(encoding="utf-8")
    out = subprocess.check_output(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], text=True)
    return code, out

s1, o1 = script_stdout("check_t1.py")
s2, o2 = script_stdout("check_t2.py")
s3, o3 = script_stdout("check_t3.py")
s4, o4 = script_stdout("check_t4.py")

def A(quote, location, kind="text"):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

tickets = [
  {
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "PRISMA screening count in Figure 1 does not reconcile",
    "headline": "The screening flowchart loses two records: 70 identified minus 17 removed should leave 53 screened, not 55.",
    "summary": "Figure 1 reports 70 records identified across the four databases (18 + 22 + 16 + 14 = 70, which checks out), then reports 7 duplicates, 8 automation-tool removals and 2 other removals before screening. That leaves 53 records to screen, yet the flowchart states 55 screened. Because the later stages (40 sought for retrieval and 35 assessed for eligibility) are built on the 55 figure, at least one flowchart number is wrong and the path from 70 identified records to the final included set cannot be reproduced as printed.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        A("(n =70)", "Systematic review method, Fig. 1 PRISMA flowchart: records identified"),
        A("ProQuest (n=18)", "Systematic review method, Fig. 1 PRISMA flowchart: records identified by database"),
        A("IEEE (n=22)", "Systematic review method, Fig. 1 PRISMA flowchart: records identified by database"),
        A("Science Direct (n=16)", "Systematic review method, Fig. 1 PRISMA flowchart: records identified by database"),
        A("Web of Science (n=14)", "Systematic review method, Fig. 1 PRISMA flowchart: records identified by database"),
        A("Duplicate records removed (n =7)", "Systematic review method, Fig. 1 PRISMA flowchart: records removed before screening"),
        A("automation tools (n = 8)", "Systematic review method, Fig. 1 PRISMA flowchart: records removed before screening"),
        A("(n =2)", "Systematic review method, Fig. 1 PRISMA flowchart: records removed for other reasons"),
        A("Records screened (n =55)", "Systematic review method, Fig. 1 PRISMA flowchart: screening stage"),
        A("Records excluded (n = 15)", "Systematic review method, Fig. 1 PRISMA flowchart: screening stage"),
        A("Reports assessed for eligibility", "Systematic review method, Fig. 1 PRISMA flowchart: eligibility stage"),
    ],
    "math_or_logic_trace": "Identified: 18+22+16+14=70, matching the reported total. Removed before screening: 7+8+2=17. Expected screened = 70-17 = 53, but Figure 1 reports 55 screened (discrepancy +2). The downstream chain is consistent only conditional on 55: 55-15=40 sought, 40-5=35 assessed, 35-21=14 included. Conditional instead on the removal counts: sought = 53-15 = 38, assessed = 38-5 = 33, included after 21 eligibility exclusions = 12. The paper does not say which of the 70, 7, 8, 2 or 55 figures is wrong, so the screened corpus size is unverifiable as printed.",
    "verification_script": s1,
    "verification_stdout": o1,
  },
  {
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "Figure 1 final included split (9 studies, 5 reports) contradicts the 14-article corpus",
    "headline": "Figure 1 ends with 9 studies but only 5 reports, while the text and Table 2 describe 14 included articles.",
    "summary": "After eligibility assessment, Figure 1 reports 35 assessed reports and lists exclusions of 6 + 5 + 5 + 4 + 1 = 21, leaving 14. The same figure then splits the endpoint into 9 studies included in the review and 5 reports of included studies. Those two lines are not separate groups to be added together: each included study has at least one report, so the number of reports cannot be smaller than the number of studies (5 is fewer than 9). The text elsewhere calls the endpoint 14 studies, articles and publications, and Table 2 lists 14 author entries, so the 9/5 split mislabels the corpus. Either the review includes 9 studies comprising 14 reports, or it includes 14 studies or articles, but Figure 1 as printed cannot show both.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        A("(n =35)", "Systematic review method, Fig. 1 PRISMA flowchart: reports assessed for eligibility"),
        A("Not AI dialogue systems (n= 6).", "Systematic review method, Fig. 1 PRISMA flowchart: reports excluded at eligibility"),
        A("Not for research and education (n=5)", "Systematic review method, Fig. 1 PRISMA flowchart: reports excluded at eligibility"),
        A("No generative modules (n=5)", "Systematic review method, Fig. 1 PRISMA flowchart: reports excluded at eligibility"),
        A("Thesis writing (n= 4)", "Systematic review method, Fig. 1 PRISMA flowchart: reports excluded at eligibility"),
        A("Editorial (n= 1)", "Systematic review method, Fig. 1 PRISMA flowchart: reports excluded at eligibility"),
        A("Studies included in review (n = 9)", "Systematic review method, Fig. 1 PRISMA flowchart: included stage"),
        A("Reports of included studies (n = 5)", "Systematic review method, Fig. 1 PRISMA flowchart: included stage"),
        A("selection of 14 studies that were identified as pertinent to further analysis in the final review phase", "Systematic review method: choosing the final samples"),
        A("The comprehensive literature review spanned 14 articles", "Abstract"),
    ],
    "math_or_logic_trace": "Eligibility exclusions: 6+5+5+4+1=21. Remaining after exclusions: 35-21=14, matching the 14 articles/studies described in the text. But the included box reports 9 studies and 5 reports: 9+5=14 only by adding two overlapping PRISMA categories as if disjoint, and 5 reports for 9 studies violates reports >= studies (minimum reports for 9 studies is 9). Hence at least one of the 9, the 5, or the text's '14 studies' label is misreported.",
    "verification_script": s2,
    "verification_stdout": o2,
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Limitations section swaps 14 articles for 14 databases",
    "headline": "The Limitations section says the search used 14 databases, but the review actually names only four databases and 14 articles.",
    "summary": "The Abstract and the Systematic review method name four databases (ProQuest, IEEE Xplore, ScienceDirect and Web of Science) and describe 14 included articles, and Figure 1 lists those same four sources. The Limitations section instead states that the study is based on a review of literature from only 14 databases. That swaps the article count (14) for the database count (4), overstating the search breadth by a factor of 3.5 and contradicting the scope limitation the section is meant to convey.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        A("The comprehensive literature review spanned 14 articles", "Abstract"),
        A("retrieved from four distinguished databases: ProQuest, IEEE Xplore, ScienceDirect,", "Abstract"),
        A("Key databases such as ProQuest, IEEE Xplore, ScienceDirect, and Web of Science were utilized for the systematic review.", "Systematic review method: conducting a literature search"),
        A("Additionally, the study is based on a review of literature from only 14", "Limitations"),
        A("databases, which, although comprehensive, might not encompass the full range of existing studies on this topic, potentially omitting relevant findings from other significant", "Limitations"),
    ],
    "math_or_logic_trace": "Databases named in Abstract/Methods/Fig. 1: ProQuest, IEEE Xplore, ScienceDirect, Web of Science = 4 databases, with per-database identified counts 18+22+16+14=70. Articles included: 14 (Abstract and text). Limitations claims 14 databases. 14/4 = 3.5-fold overstatement; the number 14 matches the article count, not the database count.",
    "verification_script": s3,
    "verification_stdout": o3,
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Discussion uses a study outside the screened 14-paper set as decision-making evidence",
    "headline": "A quantified decision-making result in the Discussion comes from a study that is not among the 14 papers in Table 2.",
    "summary": "The Discussion decision-making subsection opens by recalling three studies, matching the three included decision-making studies in the Results (Duhaylungsod and Chavez; Kim et al.; Semrl et al.). It then presents Ahmad et al. (2023) primary data from 285 students in Pakistan and China (68.9% increased laziness, 27.7% degraded decision-making, and a progressive decline) without clarifying that Ahmad et al. is outside the screened 14-paper set summarized in Table 2. A reader therefore cannot tell where the systematically included evidence ends and unscreened external evidence begins, and the only quantified decline percentages in that subsection rest on a study outside the stated corpus. This is a corpus-boundary problem, not a within-study sample drop: the 285 students are Ahmad et al.'s own primary-study sample.",
    "impact_tier": "major",
    "claim_ids": ["C1", "C4"],
    "direction": "weakens",
    "anchors": [
        A("Three studies collectively highlighted the benefits and challenges of using AI dialogue", "Discussion, decision-making abilities subsection (opening sentence)"),
        A("285 students across various universities in Pakistan and China. This study revealed that", "Discussion, decision-making abilities subsection: Ahmad et al. (2023) passage"),
        A("overreliance on AI dialogue systems embedded with generative models resulted in 68.9%", "Discussion, decision-making abilities subsection: Ahmad et al. (2023) passage"),
        A("within the AI dialogue system (Ahmad et al., 2023).", "Discussion, decision-making abilities subsection: Ahmad et al. (2023) passage"),
        A("Duhaylungsod and Chavez (2023)", "Table 2 author rows (included set)", "table"),
        A("Watts et al. (2023)", "Table 2 author rows (included set)", "table"),
    ],
    "math_or_logic_trace": "Table 2 author rows enumerated in the verification script: Alrazaq, Dergaa, Duhaylungsod and Chavez, Gao, Grassini, Kim, Koos and Wachsmann, Lee, Malik, Marzuki, Pokkakillath and Suleri, Santiago Jr, Semrl, Watts = 14 entries. 'Ahmad et al. (2023)' is not in that list (membership=False) and is not among the three Results decision-making studies (Duhaylungsod and Chavez, Kim, Semrl; membership=False). Yet the Discussion presents Ahmad et al.'s 285-student percentages (68.9%, 27.7%) inside the decision-making synthesis subsection. Included evidence and external evidence are therefore mixed without a label.",
    "verification_script": s4,
    "verification_stdout": o4,
  },
]

submission = {
  "new_tickets": tickets,
  "checks_performed": [
    "Recomputed Figure 1 identification stage: 18 + 22 + 16 + 14 = 70, matching the reported 70 records identified (pass for that subtotal).",
    "Recomputed Figure 1 first screening stage: 70 - 7 duplicates - 8 automation - 2 other = 53, versus 55 reported screened (fail; Ticket 1).",
    "Recomputed downstream Figure 1 chain conditional on 55 screened: 55 - 15 = 40 sought, 40 - 5 not retrieved = 35 assessed, 35 - 21 eligibility exclusions = 14 (internally consistent only if 55 is accepted).",
    "Recomputed Figure 1 eligibility exclusions 6 + 5 + 5 + 4 + 1 = 21 and final included box 9 studies / 5 reports against the text's 14 articles/studies/publications and Table 2's content (fail; Ticket 2).",
    "Checked database counts in Abstract, Systematic review method and Figure 1 (four named databases) against the Limitations wording 'only 14 databases' (fail; Ticket 3).",
    "Counted Table 2 author entries across Table 2 and its continuations: 14 entries (Alrazaq through Watts as enumerated in Ticket 4 script), matching the text's 14-article corpus; all Table 2 entries are dated 2022-2023, within the Table 1 inclusion window 2017-2023, so no additional row-level date breach was verifiable.",
    "Checked membership of Ahmad et al. (2023), cited with 285 students and 68.9%/27.7% in the Discussion decision-making subsection, against the 14 Table 2 author entries and the three Results decision-making studies (absent from both; Ticket 4).",
    "Triaged forensics flag flg_68578dc8cd39 (sample_drift, 285 in Discussion vs 15 in Results): dismissed as a within-study sample drop because 285 is Ahmad et al.'s primary-study sample in the Discussion and 15 is Kim et al.'s EFL participant count in the Results - different primary studies with no attrition link. Ticket 4 concerns only the separate corpus-boundary issue and does not claim sample drift.",
    "Ran the four standalone verification scripts embedded in the tickets (hardcoded Figure 1, Abstract/Limitations and Table 2 numbers; no local file reads) and captured their exact stdout."
  ]
}
out = root/"analysis/pkt_39e416431731_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(f"wrote {out} tickets={len(tickets)} anchors_ok={sum(len(t['anchors']) for t in tickets)}")
for t in tickets:
    print(t["title"])
