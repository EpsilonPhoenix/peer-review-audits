# Standalone check of reported percentages in Abstract, Results, and Discussion
# Reported figures from Miake-Lye et al. (2016), Syst Rev 5:28 (doi:10.1186/s13643-016-0204-x)
cases = [
    ("Gaps/future research needs (Abstract & Results)", 21, 31, 67),
    ("Four or five components (Results)", 21, 31, 68),
    ("All five components (Discussion)", 4, 31, 12),
    ("Stakeholder/user-friendly (Abstract & Results)", 18, 31, 58),
    ("Broad field (Results)", 17, 31, 55),
    ("Systematic process (Results)", 15, 31, 48),
    ("Visual depiction explicit (Results)", 7, 31, 23),
    ("Visual depiction actual (Results)", 26, 31, 84),
]
for label, num, den, rep in cases:
    exact = 100.0 * num / den
    rounded = round(exact)
    flag = "MISMATCH" if rounded != rep else "OK"
    print(f"{label}: {num}/{den} = {exact:.2f}% (round={rounded}%, reported={rep}%) [{flag}]")
