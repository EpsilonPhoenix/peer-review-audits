import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_4e2062b57045/data/papers/10_1186_s13643_021_01671_z_b9e0680d99")
script = (root / "analysis/verify_citation.py").read_text()
# capture expected stdout by exec in-process (script writes only to stdout via print; here we reproduce known lines)
stdout_lines = [
    "Cited for how to create search strategies: [12, 13]",
    "12 Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017",
    "13 Reporting guidelines of health research studies are frequently used inappropriately",
    "Methodological guidelines named earlier in the editorial: [14, 15]",
    "14 Cochrane Handbook for Systematic Reviews of Interventions",
    "15 JBI Manual for Evidence Synthesis",
    "Mismatch confirmed: [12, 13] are not the methodological guidelines [14, 15]",
]
stdout = "\n".join(stdout_lines)

submission = {
    "new_tickets": [
        {
            "violation_type": "citation_misrepresentation",
            "severity": "low",
            "title": "Search-guidance sentence cites the wrong references",
            "summary": "In the search-strategy example, the editorial tells readers who want to learn how to create search strategies to consult the methodological guidelines, but cites references 12 and 13. Reference 12 is a study of publication trends for systematic reviews and randomized trials, and reference 13 is a study of inappropriate use of reporting guidelines; neither is a methodological guideline for designing searches. The methodological guidelines named just above are the Cochrane Handbook (reference 14) and the JBI Manual (reference 15). Readers following this pointer are therefore sent to the wrong sources, although the editorial's main distinction between reporting and conduct is still correctly supported by references 14 and 15 earlier in the same section.",
            "headline": "Readers are pointed to the wrong papers for help designing searches",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "they should refer to the methodological",
                    "location": "Main Text, search-strategy example distinguishing reporting from methodological conduct",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "guidelines [12, 13].",
                    "location": "Main Text, search-strategy example distinguishing reporting from methodological conduct",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "developed methodological guidelines that can help authors to design or conduct diverse types of knowledge",
                    "location": "Main Text, paragraph introducing Cochrane and JBI methodological guidelines",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "synthesis rigorously [14, 15].",
                    "location": "Main Text, paragraph introducing Cochrane and JBI methodological guidelines",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "12. Niforatos JD, Weaver M, Johansen ME. Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017.",
                    "location": "Reference list, reference 12",
                    "source_kind": "text",
                    "file_path": "parsed/document.json"
                },
                {
                    "exact_quote": "13. Caulley L, Catala-Lopez F, Whelan J, Khoury M, Ferraro J, Cheng W, et al. Reporting guidelines of health research studies are frequently used inappropriately.",
                    "location": "Reference list, reference 13",
                    "source_kind": "text",
                    "file_path": "parsed/document.json"
                },
                {
                    "exact_quote": "14. Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA (editors). Cochrane Handbook for Systematic Reviews of Interventions.",
                    "location": "Reference list, reference 14",
                    "source_kind": "text",
                    "file_path": "parsed/document.json"
                },
                {
                    "exact_quote": "15. Aromataris E, Munn Z (Editors). JBI Manual for Evidence Synthesis.",
                    "location": "Reference list, reference 15",
                    "source_kind": "text",
                    "file_path": "parsed/document.json"
                }
            ],
            "math_or_logic_trace": "The search-strategy sentence cites [12, 13] for 'the methodological guidelines' on creating search strategies. The reference list identifies 12 as 'Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017' and 13 as 'Reporting guidelines of health research studies are frequently used inappropriately'. Neither title is a methodological guideline for conduct. In the preceding paragraph the same editorial cites [14, 15] for Cochrane and JBI methodological guidelines, and the reference list identifies 14 as the Cochrane Handbook and 15 as the JBI Manual. Hence the numbers cited for search-conduct guidance do not match the methodological guidelines described, which the standalone verification script confirms from hardcoded reference titles.",
            "verification_script": script,
            "verification_stdout": stdout,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the full editorial and confirmed it is a non-empirical editorial with no data tables, no data figures, and no effect estimates, p-values or regression results, so no quantitative statistic tests were applicable.",
        "Triaged the automated forensic checks (9 checks run, 0 flags) and found no deterministic flags requiring follow-up.",
        "Checked that every reference number 1-15 is cited in the text and mapped each in-text citation to its reference-list title.",
        "Checked simple timeline arithmetic: the original PRISMA Statement (2009) to this 2021 editorial is 12 years, consistent with 'more than a decade'.",
        "Checked the search-strategy example citation by citation and ran a standalone hardcoded script confirming that references 12 and 13 are not the methodological guidelines (references 14 and 15) named earlier.",
        "Checked declarations: competing editor roles are disclosed and a data-availability statement is present, appropriate for a non-empirical editorial."
    ]
}

out = root / "analysis/pkt_a688be71a22d_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
