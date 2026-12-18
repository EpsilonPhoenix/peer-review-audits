# Table 1 (Section 5.2 claim: "Out of the 16 reviewed studies ... only 6 report saturation.")
# Hardcoded Table 1 rows transcribed from the paper's Table 1 coding:
# status = saturation described as reached/until-X in Table 1, not reported, or referencing-only.
rows = [
    ("Weniger and Jarchow (2024)", "reported"),
    ("Fehrer et al. (2024)", "not_reported"),
    ("van Offenbeek et al. (2024)", "not_reported"),
    ("Klammer et al. (2023)", "ambiguous_referencing_only"),
    ("Jia et al. (2023)", "not_reported"),
    ("Bouncken et al. (2023)", "reported"),
    ("Buesching et al. (2023)", "reported"),
    ("Principato et al. (2023)", "not_reported"),
    ("Schell et al. (2023)", "reported"),
    ("Piepponen et al. (2022)", "reported"),
    ("Diaz-Moriana et al. (2024)", "reported"),
    ("Suseno and Abbott (2021)", "not_reported"),
    ("Tiberius et al. (2021)", "reported"),
    ("Soto-Simeone and Kautonen (2021)", "not_reported"),
    ("van Burg et al. (2014)", "not_reported"),
    ("Nag and Gioia (2012)", "reported"),
    ("Clark et al. (2010)", "not_reported"),
]
total = len(rows)
reported = sum(1 for _, s in rows if s == "reported")
not_reported = sum(1 for _, s in rows if s == "not_reported")
ambiguous = sum(1 for _, s in rows if s == "ambiguous_referencing_only")
print(f"Table 1 rows counted: {total}")
print(f"Clearly report saturation (until/reached wording in Table 1): {reported}")
print(f"Not explicitly reported: {not_reported}")
print(f"Ambiguous referencing-only (Klammer et al. 2023, 'Referencing (Guest et al. 2006)'): {ambiguous}")
print(f"Claimed in Section 5.2: 16 total, 6 report saturation")
print(f"Claimed proportion: 6/16 = {6/16:.3f}")
print(f"Actual clear proportion: {reported}/{total} = {reported/total:.3f}")
print(f"Actual proportion if ambiguous counted as reporting: {reported+ambiguous}/{total} = {(reported+ambiguous)/total:.3f}")
print(f"Mismatch: total {total} vs claimed 16 (difference {total-16:+d}); clear reporters {reported} vs claimed 6 (difference {reported-6:+d})")
