import json, pathlib, subprocess, sys
root = pathlib.Path("/tmp/apr-swarm-work/paper_63e3ea5c0392/data/papers/10_1007_s11846_025_00881_2_f593aa4e0d")

def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text()
    out = subprocess.check_output([sys.executable, str(p)], text=True)
    return code, out.rstrip("\n")

code_a, out_a = script_and_stdout("verify_a.py")
code_b, out_b = script_and_stdout("verify_b.py")
code_c, out_c = script_and_stdout("verify_c.py")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "Section 5.2 saturation count for Gioia studies does not match Table 1 (16 and 6 claimed; 17 rows and 8 clear reports counted)",
            "headline": "The paper says only 6 of 16 Gioia studies report saturation, but its own Table 1 lists 17 studies and 8 clear saturation reports.",
            "summary": "Section 5.2 states that, out of 16 Gioia-approach studies, only 6 report saturation. Table 1 actually contains 17 distinct studies. Eight of them describe saturation as reached or as continuing until no new insights emerged (Weniger and Jarchow 2024; Bouncken et al. 2023; Buesching et al. 2023; Schell et al. 2023; Piepponen et al. 2022; Diaz-Moriana et al. 2024; Tiberius et al. 2021; Nag and Gioia 2012). Eight say saturation was not explicitly reported, and one (Klammer et al. 2023) only says 'Referencing (Guest et al. 2006)', which is neither a clear report that saturation was reached nor a 'not reported' entry. Even excluding that ambiguous row, the clear count is 8 of 17 (47.1%), not 6 of 16 (37.5%); counting the ambiguous row as reporting would give 9 of 17 (52.9%). The published denominator and numerator therefore distort how rarely saturation is reported in this group.",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                anchor("Table 1 Exemplary studies in the Gioia approach", "Table 1 caption", "table"),
                anchor("tices are not detailed on a regular basis. Out of the 16 reviewed studies that followed", "Section 5.2, sentence giving the denominator", "text"),
                anchor("the Gioia approach, only 6 report saturation.", "Section 5.2, sentence giving the numerator", "text"),
                anchor("Saturation: coding until most relevant categories", "Table 1, Weniger and Jarchow (2024) row, saturation entry (first part)", "table"),
                anchor("could be integrated into theoretical framework.", "Table 1, Weniger and Jarchow (2024) row, saturation entry (second part)", "table"),
                anchor("collection and continued until a saturation point", "Table 1, Tiberius et al. (2021) row, saturation entry", "table"),
                anchor("Saturation: Referencing (Guest et al. 2006)", "Table 1, Klammer et al. (2023) row, saturation entry", "table"),
                anchor("Saturation: not explicitly reported.", "Table 1, example of a 'not explicitly reported' saturation entry (repeated for several studies)", "table"),
                anchor("emerging categories and reached data saturation", "Table 1, Piepponen et al. (2022) row, saturation entry", "table"),
            ],
            "math_or_logic_trace": "Transcribed every distinct Table 1 source row: Weniger and Jarchow 2024, Fehrer et al. 2024, van Offenbeek et al. 2024, Klammer et al. 2023, Jia et al. 2023, Bouncken et al. 2023, Buesching et al. 2023, Principato et al. 2023, Schell et al. 2023, Piepponen et al. 2022, Diaz-Moriana et al. 2024, Suseno and Abbott 2021, Tiberius et al. 2021, Soto-Simeone and Kautonen 2021, van Burg et al. 2014, Nag and Gioia 2012, Clark et al. 2010 = 17 rows, not 16. Classified each row by its Table 1 saturation entry: 8 describe continuing until saturation/no new insights (clear reports), 8 say 'not explicitly reported', and 1 (Klammer) only references Guest et al. 2006. Hence 8 clear reporters (8/17=0.471), or 9/17=0.529 at most if the ambiguous row is counted, versus the claimed 6/16=0.375. The mismatch is +1 on the denominator and at least +2 on the numerator.",
            "verification_script": code_a,
            "verification_stdout": out_a,
            "related_flag_ids": []
        },
        {
            "violation_type": "citation_misrepresentation",
            "severity": "medium",
            "title": "Section 5.2 list of saturation-reporting Gioia studies names a non-Table 1 study, omits two Table 1 reporters, and misclassifies Piepponen et al.",
            "headline": "The six studies named as reporting saturation in the Gioia section do not match the studies Table 1 actually codes that way.",
            "summary": "Section 5.2 names six studies by saturation type: data saturation for 'Bouncken and Tiberius 2023' and Buesching et al. 2023, code saturation for Nag and Gioia 2012, and theoretical saturation for Diaz-Moriana et al. 2024, Piepponen et al. 2022 and Schell et al. 2023. 'Bouncken and Tiberius (2023)' is not a Table 1 Gioia study; the paper discusses that study in the Bouncken-approach section and Table 3, whereas Table 1's similarly named study is 'Bouncken et al. (2023)', whose Table 1 entry does describe continuing until a saturation point. Two Table 1 studies that describe saturation in those terms, Weniger and Jarchow (2024) and Tiberius et al. (2021), are omitted from the Section 5.2 list. Piepponen et al. (2022) is also classified differently in the two places: Table 1 says 'reached data saturation', while the Section 5.2 list places it under theoretical saturation. Only five of the six text-named studies are clear Table 1 saturation reporters under their stated names, so the named evidence for the 'only 6' claim does not correspond to Table 1.",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                anchor("Some studies indicate data saturation (Bouncken and Tiberius 2023; Buesching", "Section 5.2, saturation-type list (first part)", "text"),
                anchor("et al. 2023), code saturation (Nag and Gioia 2012), and theoretical saturation (Diaz-", "Section 5.2, saturation-type list (second part)", "text"),
                anchor("Moriana et al. 2024; Piepponen et al. 2022; Schell et al. 2023). Yet, saturation prac", "Section 5.2, saturation-type list (third part)", "text"),
                anchor("the diversity of cases and perspectives (Bouncken and Tiberius 2023).", "Section 7.1 (Bouncken approach), discussion of Bouncken and Tiberius (2023) outside the Gioia section", "text"),
                anchor("The studies presented in Table 3 vary from single case (Gartner et al. 2024) to", "Section 7.1, sentence introducing the Table 3 studies", "text"),
                anchor("Saturation: coding until most relevant categories", "Table 1, Weniger and Jarchow (2024) row, saturation entry omitted from the Section 5.2 list", "table"),
                anchor("collection and continued until a saturation point", "Table 1, Tiberius et al. (2021) row, saturation entry omitted from the Section 5.2 list", "table"),
                anchor("process until reaching a saturation point where", "Table 1, Bouncken et al. (2023) row, saturation entry (the Table 1 Bouncken study, distinct from 'Bouncken and Tiberius 2023')", "table"),
                anchor("emerging categories and reached data saturation", "Table 1, Piepponen et al. (2022) row, which calls it data saturation rather than theoretical saturation", "table"),
            ],
            "math_or_logic_trace": "Set comparison. Text-named set (6): {Bouncken and Tiberius 2023, Buesching et al. 2023, Nag and Gioia 2012, Diaz-Moriana et al. 2024, Piepponen et al. 2022, Schell et al. 2023}. Table 1 clear-reporter set (8): {Weniger and Jarchow 2024, Bouncken et al. 2023, Buesching et al. 2023, Schell et al. 2023, Piepponen et al. 2022, Diaz-Moriana et al. 2024, Tiberius et al. 2021, Nag and Gioia 2012}. Intersection = 5 (Buesching, Nag and Gioia, Diaz-Moriana, Piepponen, Schell). Text-only = 1 (Bouncken and Tiberius 2023, a Table 3/Bouncken-approach study in the paper). Table-only = 3 (Weniger and Jarchow, Bouncken et al., Tiberius et al.). Piepponen type: Table 1 = data saturation; Section 5.2 list = theoretical saturation.",
            "verification_script": code_b,
            "verification_stdout": out_b,
            "related_flag_ids": []
        },
        {
            "violation_type": "code_table_mismatch",
            "severity": "low",
            "title": "Section 5.2 calls Fehrer et al. (2024) and Klammer et al. (2023) heterogeneous-view multiple-case studies, but Table 1 codes both cases as high homogeneity",
            "headline": "Two studies presented as giving varied views across contexts are coded in Table 1 as similar-case (high-homogeneity) studies.",
            "summary": "Section 5.2 says multiple-case studies, naming Fehrer et al. (2024) and Klammer et al. (2023), 'offer heterogeneous views across different contexts', and links this to increasing external validity. Table 1 instead codes Fehrer et al. (2024) as 'Case homogeneity high (case and informant)' and Klammer et al. (2023) as 'Case homogeneity high' for cases. Section 5.2 itself, a few sentences later, also describes Fehrer et al. (2024) as a case of informant homogeneity. The heterogeneity/external-validity example therefore contradicts the paper's own Table 1 coding for both named studies. This is a localized misdescription of the sampling pattern; it does not by itself change the saturation recount, but it weakens the section's use of these studies as evidence for varied-context benefits.",
            "impact_tier": "minor",
            "claim_ids": ["C1", "C4"],
            "direction": "weakens",
            "anchors": [
                anchor("the focal environment. On the other hand, multiple-case studies (Fehrer et al. 2024;", "Section 5.2, heterogeneous-views sentence (first part)", "text"),
                anchor("Klammer et al. 2023) offer heterogeneous views across different contexts, increas", "Section 5.2, heterogeneous-views sentence (second part)", "text"),
                anchor("Case homogeneity high (case and informant)", "Table 1, Fehrer et al. (2024) row, homogeneity coding", "table"),
                anchor("Case homogeneity high, Informant", "Table 1, Klammer et al. (2023) row, case homogeneity coding (informant word is cut off in the table entry)", "table"),
                anchor("Nevertheless, several works contain cases of informant homogeneity (Fehrer et al.", "Section 5.2, later sentence in the same section describing Fehrer et al. (2024) as informant homogeneity", "text"),
            ],
            "math_or_logic_trace": "Logic check on the two named studies. Text claim: Fehrer et al. (2024) and Klammer et al. (2023) are presented as multiple-case studies offering heterogeneous views across contexts. Table 1 coding: Fehrer = case homogeneity high (case and informant); Klammer = case homogeneity high. Homogeneity high is the opposite coding direction from heterogeneous cases. Count of named studies whose Table 1 case coding contradicts the heterogeneous-views description = 2 of 2. The later Section 5.2 sentence independently confirms Fehrer informant homogeneity.",
            "verification_script": code_c,
            "verification_stdout": out_c,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recounted every distinct source row in Table 1 (17 rows across its three parts) and classified each row's saturation entry as a clear report (until/reached/no-new-insights wording), 'not explicitly reported', or the single ambiguous referencing-only entry for Klammer et al. (2023); compared the result with the Section 5.2 claim of 16 studies and 6 reporting saturation.",
        "Cross-checked the six studies named by saturation type in Section 5.2 against the Table 1 saturation reporters, checking for omitted Table 1 reporters (Weniger and Jarchow 2024; Tiberius et al. 2021; Bouncken et al. 2023), a non-Table 1 name (Bouncken and Tiberius 2023, discussed in the Bouncken-approach section/Table 3), and the Piepponen et al. (2022) data-versus-theoretical saturation classification.",
        "Checked Section 5.2 statements about single- versus multiple-case designs and heterogeneous views against Table 1 case numbers and homogeneity/heterogeneity coding, including Fehrer et al. (2024), Klammer et al. (2023), Jia et al. (2023) and van Offenbeek et al. (2024); the Fehrer/Klammer heterogeneity description is ticketed, while the van Offenbeek single-case (1 case, 59 interviews in 8 departments) and Jia informant-heterogeneity descriptions match their Table 1 coding.",
        "Checked case and informant numbers appearing in the surrounding text against Table 1 (for example van Offenbeek et al. 2024: 1 hospital case, 59 interviews, 8 departments; Soto-Simeone and Kautonen 2021: 21 individual cases/interviews) and found no additional provable numeric mismatch in Sections 5.1-5.2 beyond the saturation denominator/numerator tickets.",
        "Reviewed the level-of-analysis coding in Table 1 against the Section 4 level taxonomy (micro, individual, team, organization, industry, meta-organizational) for every row; no level assignment could be shown to be internally impossible from the paper alone (some like Suseno and Abbott's individual-level label with a single study case are ambiguous rather than provably wrong), so no speculative level-of-analysis ticket was opened.",
        "Reviewed forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem) and confirmed there are no replication files to re-run; the tickets above rest on internal recounts of Table 1 codings versus Section 5.2 text, verified with standalone scripts hardcoding the cited numbers."
    ]
}

out_path = root / "analysis" / "pkt_bfcc3443bd98_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out_path}")
