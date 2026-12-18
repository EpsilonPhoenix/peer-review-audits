import json, subprocess, sys, textwrap
from pathlib import Path

script1 = """# Table 2 case numbers are copied from the Case # column of Table 2
# in the paper (Section 6.2 discusses these studies).
studies_cases = [
    ("Liu et al. (2024b)", 1),
    ("Seran et al. (2024)", 1),
    ("Crosina (2024)", 1),
    ("Su et al. (2023)", 4),
    ("Zeng et al. (2023)", 1),
    ("Dattee et al. (2022)", 1),
    ("Soluk and Kammerlander (2021)", 15),
    ("Zuzul and Tripsas (2020)", 4),
    ("Li and Piezunka (2020)", 7),
    ("Ozcan and Hannah (2020b)", 5),
    ("Murray et al. (2020a)", 8),
    ("Cohen et al. (2019)", 8),
    ("McDonald and Gao (2019)", 2),
    ("Hannah and Eisenhardt (2018)", 5),
    ("Dalpiaz et al. (2016)", 1),
    ("Davis and Eisenhardt (2011)", 8),
]
total = len(studies_cases)
single = sum(1 for _, cases in studies_cases if cases == 1)
print(f"Table 2 studies counted: {total}")
print(f"Single-case studies (Case # = 1): {single}")
print(f"Section 6.2 first says 6 out of 18 studies: 6/18 = {6/18*100:.1f}%")
print(f"Correct share with the Table 2 count: 6/16 = {6/16*100:.1f}%")
print(f"Denominator gap: 18 - {total} = {18-total}")
print(f"Single-case studies are {single} of {total}, a minority, not a majority.")
assert total == 16 and single == 6
"""

script2 = """# Single-case rows in Table 2 give interviews and, where stated, informants.
# Dalpiaz et al. (2016): 26 interviews, 20 informants.
# Liu et al. (2024b): 69 interviews, no informant-person count in the row.
# Crosina (2024): 116 interviews, 49 informants interviewed twice.
table2_single = {
    "Dalpiaz et al. (2016)": {"interviews": 26, "informants": 20},
    "Liu et al. (2024b)": {"interviews": 69, "informants": None},
    "Crosina (2024)": {"interviews": 116, "informants": 49},
}
# Section 6.2 first calls 20, 69 and 119 the numbers of informants.
# Section 6.2 later calls 26 to 116 the range of informant numbers.
crosina_first_claim = 119
crosina_later_claim = 116
dalpiaz_later_claim = 26
print("Dalpiaz et al. (2016): Table 2 = 26 interviews and 20 informants.")
print(f"Later Section 6.2 range starts at {dalpiaz_later_claim}, which equals the interview count, not 20 informants.")
print("Liu et al. (2024b): Table 2 = 69 interviews; calling 69 the informant number uses interviews as informants.")
print("Crosina (2024): Table 2 = 116 interviews and 49 informants.")
print(f"First Section 6.2 claim of 119 informants exceeds 116 interviews by {crosina_first_claim-116} and 49 informants by {crosina_first_claim-49}.")
print(f"Later Section 6.2 claim of 116 informants equals the interview count and exceeds 49 informants by {crosina_later_claim-49}.")
assert table2_single["Crosina (2024)"] == {"interviews": 116, "informants": 49}
assert table2_single["Dalpiaz et al. (2016)"] == {"interviews": 26, "informants": 20}
assert crosina_first_claim not in (116, 49)
"""

script3 = """# Multiple-case rows in Table 2: (study, Case #, interviews in Table 2).
multi_case = [
    ("Su et al. (2023)", 4, 31),
    ("Soluk and Kammerlander (2021)", 15, 127),
    ("Zuzul and Tripsas (2020)", 4, 18),
    ("Li and Piezunka (2020)", 7, 183),
    ("Ozcan and Hannah (2020b)", 5, 56),
    ("Murray et al. (2020a)", 8, 38),
    ("Cohen et al. (2019)", 8, 70),
    ("McDonald and Gao (2019)", 2, 89),
    ("Hannah and Eisenhardt (2018)", 5, 95),
    ("Davis and Eisenhardt (2011)", 8, 72),
]
claimed_low_informants = 15
soluk_cases = 15
soluk_interviews = 127
min_interviews_study, _, min_interviews = min(multi_case, key=lambda row: row[2])
max_interviews_study, _, max_interviews = max(multi_case, key=lambda row: row[2])
print(f"Section 6.2 says multiple-case informants range from 15 (Soluk and Kammerlander 2021).")
print(f"But 15 is Soluk and Kammerlander's Case # in Table 2; its interview count is {soluk_interviews}.")
print(f"Smallest Table 2 interview count among multiple-case studies: {min_interviews} ({min_interviews_study}).")
print(f"Largest Table 2 interview count among multiple-case studies: {max_interviews} ({max_interviews_study}).")
print(f"Claimed low end 15 is neither the smallest interview count ({min_interviews}) nor Soluk's interview count ({soluk_interviews}).")
assert claimed_low_informants == soluk_cases
assert min_interviews == 18 and max_interviews == 183
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.strip()

for s in (script1, script2, script3):
    print(run(s))
    print("---")

submission = {
    "new_tickets": [
        {
            "violation_type": "sample_size_drift",
            "severity": "high",
            "title": "Table 2 has 16 studies, not 18",
            "headline": "Table 2 lists 16 studies, so the text's '6 out of 18' denominator is wrong.",
            "impact_tier": "major",
            "summary": "Section 6.2 first describes the single-case designs as 6 out of 18 studies and says they dominate, then a few paragraphs later uses 16 for the saturation count (3 out of 16). Counting every row in Table 2 gives 16 studies in total and 6 single-case studies, so the 18 denominator is unexplained and 6 of 16 is a minority, not a dominant majority. A reader cannot tell which denominator underlies the section's shares for single- versus multiple-case designs.",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {"exact_quote": "of cases while studies follow purposes. The single-case designs dominate with 6 out", "location": "Section 6.2, discussion of Table 2 single-case designs", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "of 18 studies (Crosina 2024; Zeng et al. 2024; Séran et al. 2024). Interestingly, these", "location": "Section 6.2, discussion of Table 2 single-case designs", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "and data saturation (Su et al. 2023). In 3 out of 16 cases, we find no information about", "location": "Section 6.2, saturation reporting in Table 2 studies", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "Table 2 Exemplary studies in the Eisenhardt approach", "location": "Table 2 heading", "source_kind": "table", "file_path": "parsed/paper.md"},
            ],
            "math_or_logic_trace": "List the 16 Table 2 studies with their case numbers (Liu 1, Seran 1, Crosina 1, Su 4, Zeng 1, Dattee 1, Soluk 15, Zuzul 4, Li 7, Ozcan 5, Murray 8, Cohen 8, McDonald 2, Hannah 5, Dalpiaz 1, Davis 8). Total = 16, single-case (Case #=1) = 6. Hence 6/18=33.3% in the text uses a denominator 2 larger than the table, while the correct share is 6/16=37.5%, still a minority. The later '3 out of 16' uses the table's actual total, confirming the internal switch from 18 to 16.",
            "verification_script": script1,
            "verification_stdout": run(script1),
            "related_flag_ids": [],
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "Single-case interview counts are presented as informant counts",
            "headline": "The paper counts interviews as people for single-case studies, and gives Crosina as 119 informants when Table 2 says 49 informants.",
            "impact_tier": "major",
            "summary": "For single-case studies Section 6.2 says informants include 69 for Liu et al. and even 119 for Crosina, then later says informants range from 26 (Dalpiaz) to 116 (Crosina). Table 2 shows Dalpiaz had 26 interviews with 20 informants, Liu had 69 interviews (no informant-person count in the row), and Crosina had 116 interviews with 49 informants interviewed twice. The text therefore treats repeated interviews as separate informants and invents a 119 figure that matches neither 116 interviews nor 49 informants. This distorts the paper's evidence about how many people support saturation in single-case Eisenhardt studies.",
            "claim_ids": ["C2", "C5"],
            "direction": "weakens",
            "anchors": [
                {"exact_quote": "provided multiple informants contribute, such as 20 (Dalpiaz et al. 2016), 69 (Liu et", "location": "Section 6.2, single-case studies and informant numbers", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "al. 2024b), or even 119 (Crosina 2024). Saturation appears to be highly dependent on", "location": "Section 6.2, single-case studies and informant numbers", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "studies involve various and typically high numbers of informants ranging from 26", "location": "Section 6.2, Table 2 single-case informant range", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "(Dalpiaz et al. 2016) to 116 (Crosina 2024), often interviewed over extended peri", "location": "Section 6.2, Table 2 single-case informant range", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "116 interviews", "location": "Table 2, Crosina (2024) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "49 informants", "location": "Table 2, Crosina (2024) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "26 interviews.", "location": "Table 2, Dalpiaz et al. (2016) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "20 informants:", "location": "Table 2, Dalpiaz et al. (2016) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "69 interviews", "location": "Table 2, Liu et al. (2024b) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
            ],
            "math_or_logic_trace": "Table 2: Dalpiaz 26 interviews/20 informants, Liu 69 interviews/no person count in the row, Crosina 116 interviews/49 informants. First text claim: 20, 69, 119 as informants -> Crosina 119-116=3 above the interview count and 119-49=70 above the informant count; Liu's 69 is the interview count. Later text claim: informants range 26 to 116 -> 26 is Dalpiaz's interviews (person count 20) and 116 is Crosina's interviews (person count 49, excess 67). Interviews with the same person counted twice cannot be added as people.",
            "verification_script": script2,
            "verification_stdout": run(script2),
            "related_flag_ids": [],
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "medium",
            "title": "The multiple-case informant range starts with a case count",
            "headline": "The supposed minimum of 15 informants is really Soluk's 15 cases; Table 2 shows 127 interviews for that study.",
            "impact_tier": "minor",
            "summary": "Section 6.2 first uses 15 correctly as Soluk and Kammerlander's number of cases, then says multiple-case informants range from 15 (Soluk and Kammerlander) to 183 (Li and Piezunka). In Table 2, 15 is Soluk's case number and the study reports 127 interviews, so 15 is not a count of people for that study. Among the multiple-case rows the smallest interview count is 18 (Zuzul and Tripsas), not 15, and 183 is Li and Piezunka's interview count rather than a stated number of distinct informants. The low end of the stated range is therefore misattributed, although correcting it to 18 interviews does not by itself overturn the section's broader saturation point.",
            "claim_ids": ["C2", "C5"],
            "direction": "weakens",
            "anchors": [
                {"exact_quote": "to 15 (Soluk and Kammerlander 2021), with a majority involving an even number", "location": "Section 6.2, multiple-case study case-number range", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "multiple case studies, the number of informants ranges from 15 (Soluk and Kam", "location": "Section 6.2, multiple-case informant range", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "merlander 2021) to 183 (Li and Piezunka 2020). Most studies show a high level of", "location": "Section 6.2, multiple-case informant range", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "127 interviews.", "location": "Table 2, Soluk and Kammerlander (2021) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "18 interviews", "location": "Table 2, Zuzul and Tripsas (2020) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
                {"exact_quote": "183 interviews", "location": "Table 2, Li and Piezunka (2020) row, Informants column", "source_kind": "table", "file_path": "parsed/paper.md"},
            ],
            "math_or_logic_trace": "Multiple-case Table 2 interview counts are Su 31, Soluk 127, Zuzul 18, Li 183, Ozcan 56, Murray 38, Cohen 70, McDonald 89, Hannah 95, Davis 72. Minimum is 18 (Zuzul) and maximum is 183 (Li). The text's low end, 15 attributed to Soluk, equals Soluk's Case # (used as the case range maximum two sentences earlier), not its 127 interviews and not any stated informant-person count. Hence 15 cannot be the informant-range minimum for Table 2.",
            "verification_script": script3,
            "verification_stdout": run(script3),
            "related_flag_ids": [],
        },
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recounted every Table 2 study and its Case # across the three parts of Table 2: 16 studies in total, 6 single-case and 10 multiple-case.",
        "Checked Section 6.2 denominators against that recount: 6 out of 18 for single-case designs versus 3 out of 16 for studies with no saturation information.",
        "Checked case-number ranges for multiple-case studies: 2 (McDonald and Gao) to 15 (Soluk and Kammerlander), with 6 even-numbered and 4 odd-numbered multiple-case studies.",
        "Checked single-case informant claims against Table 2 interview and informant-person counts for Dalpiaz, Liu and Crosina, including the 119 figure and the 26-to-116 range.",
        "Checked multiple-case informant claims against Table 2: Soluk's 15 cases and 127 interviews, the smallest multiple-case interview count of 18 (Zuzul and Tripsas), and Li and Piezunka's 183 interviews.",
        "Recounted saturation wording in Table 2: three rows are marked as not explicitly reporting saturation (Hannah and Eisenhardt, Dalpiaz et al., and Davis and Eisenhardt), which matches a 3-of-16 statement only with the 16-study denominator.",
        "Checked theoretical-sampling and homogeneity coding in Table 2 rows for Section 6.2 statements; most rows describe theoretical sampling for cases or interviewees and high informant homogeneity, so no separate ticket was opened for those descriptions.",
        "Reviewed the deterministic forensics summary (no flags reported) and confirmed each ticket above with a standalone calculation using only numbers copied from Table 2 and Section 6.2.",
    ],
}

out = Path("analysis/pkt_5a3406c8b225_submission.json")
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {out}")
