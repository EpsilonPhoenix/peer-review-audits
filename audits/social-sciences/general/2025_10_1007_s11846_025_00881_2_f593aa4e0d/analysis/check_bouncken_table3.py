# Audit recount of Table 3 (Section 7.1): studies, cases, saturation coding.
# Data hardcoded from Table 3 rows in the paper.
studies = [
    # (source, case_number, saturation_cell_summary)
    ("Kallmuenzer et al. (2024)", 7, "data saturation was reached"),
    ("Leso et al. (2024)", 4, "not explicitly reported"),
    ("Gernsheimer et al. (2024)", 3, "until theoretical saturation was reached"),
    ("Antonio et al. (2024)", 15, "until we could not gain further theoretical insights"),
    ("Gartner et al. (2024)", 1, "triangulation/reliability/quality control only; no saturation-reached claim"),
    ("Bouncken and Tiberius (2023)", 17, "not explicitly reported"),
    ("Cardinali et al. (2023)", 19, "until theoretical saturation was reached"),
    ("Bootz and Lievre (2023)", 1, "not explicitly reported"),
    ("Schonherr et al. (2023)", 12, "until theoretical saturation was reached"),
    ("Gatignon and Capron (2023)", 1, "not explicitly reported"),
    ("Yigit and Kanbach (2023)", 13, "detailed information; searching for additional data; no saturation-reached claim (ambiguous)"),
    ("Czakon et al. (2023)", 15, "to obtain greater theoretical saturation"),
    ("Lingens et al. (2022)", 8, "get as many as possible to check inconsistencies; no saturation-reached claim"),
    ("Smiljic et al. (2022)", 5, "not explicitly reported"),
]
explicit_not = [s for s, _, sat in studies if sat == "not explicitly reported"]
clear_reported = [
    "Kallmuenzer et al. (2024)", "Gernsheimer et al. (2024)", "Antonio et al. (2024)",
    "Cardinali et al. (2023)", "Schonherr et al. (2023)", "Czakon et al. (2023)",
]
no_reached_claim = [
    "Gartner et al. (2024)", "Lingens et al. (2022)",
    "Yigit and Kanbach (2023)",
]
print(f"Table 3 study rows listed: {len(studies)}")
print(f"Explicit 'not explicitly reported': {len(explicit_not)} {explicit_not}")
print(f"Clear saturation-reached reports: {len(clear_reported)} {clear_reported}")
print(f"No saturation-reached claim (incl. ambiguous Yigit): {len(no_reached_claim)} {no_reached_claim}")
print(f"Not clearly reported = explicit + no-claim = {len(explicit_not) + len(no_reached_claim)}")
print(f"Text claim (Section 7.1): 6 out of 13 did not report saturation")
print(f"Denominator match: {len(studies)} == 13 ? {len(studies) == 13}")
case_nums = {s: c for s, c, _ in studies}
print(f"Antonio cases: {case_nums['Antonio et al. (2024)']}")
print(f"Bouncken and Tiberius cases: {case_nums['Bouncken and Tiberius (2023)']}")
print(f"Cardinali cases: {case_nums['Cardinali et al. (2023)']}")
print(f"Maximum cases in Table 3: {max(case_nums.values())} ({max(case_nums, key=case_nums.get)})")
print(f"Claimed maximum in text: 15; actual max - claimed = {max(case_nums.values()) - 15}")
four_case = [s for s, c, _ in studies if c == 4]
print(f"Four-case Table 3 studies: {four_case}")
print(f"Artyukhov et al. (2024) in Table 3 sources: {'Artyukhov et al. (2024)' in case_nums}")
single = [s for s, c, _ in studies if c == 1]
print(f"Single-case studies: {len(single)} {single}; multi-case: {len(studies)-len(single)}")
