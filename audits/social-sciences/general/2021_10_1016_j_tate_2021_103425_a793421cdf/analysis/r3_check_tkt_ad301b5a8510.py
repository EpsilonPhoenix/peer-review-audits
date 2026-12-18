# New R3 check (ticket tkt_ad301b5a8510): are the Sample Characteristics
# averages for job satisfaction based on all 14 studies / 6,678 teachers,
# or only on studies reporting each characteristic?
# Hardcoded from Table 2: (N, Age, Experience, %Female); '-' coded None.
# Paper reports (Results: Sample Characteristics): 37.8 years old,
# 68.9% female, 12.1 years of experience, directly after the 6,678 total.
studies = [
    (450, 35.84, None, 38.22), (125, 39.00, 13.00, 34.00),
    (178, None, None, None), (177, None, 16.37, None),
    (2060, None, 13.80, 74.80), (498, None, 9.48, 94.10),
    (423, 42.47, 16.08, 88.00), (191, 33.70, 3.30, 65.60),
    (420, 42.00, 15.00, 43.00), (165, 36.40, 10.00, 74.54),
    (210, 35.00, None, 100.00), (493, None, None, 57.20),
    (291, None, None, None), (997, 38.16, 12.29, 88.60),
]
reported = {"age": 37.8, "experience": 12.1, "pct_female": 68.9}
print(f"All Table 2 job-satisfaction studies: k={len(studies)}, N={sum(s[0] for s in studies)}")
for idx, label in [(1, "age"), (2, "experience"), (3, "pct_female")]:
    rows = [s for s in studies if s[idx] is not None]
    ns = sum(s[0] for s in rows)
    simple = sum(s[idx] for s in rows) / len(rows)
    weighted = sum(s[idx] * s[0] for s in rows) / ns
    print(f"{label}: available k={len(rows)}/14, N={ns} | simple mean of available study means={simple:.2f} "
          f"| teacher-weighted over same subset={weighted:.2f} | paper reports {reported[label]}")
print("Conclusion: reported averages match unweighted available-case means, not all-teacher values;")
print("no subset k/N is stated next to the 6,678-teacher total or the moderator tests.")
