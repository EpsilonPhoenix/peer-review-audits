# Standalone check of the job-satisfaction sample averages in the Results
# ("a total of 6,678 teachers were recruited. They were on average 37.8 years
# old, 68.9% female, and had 12.1 years of experience").
# Hardcoded from Table 2: (N, Age, Experience, %Female), '-' coded None.
# Pure stdlib: compare the paper's numbers with (a) the simple average of
# the available study means and (b) the teacher-weighted average over the
# same available studies.
studies = [  # N, age, experience, pct_female
    (450, 35.84, None, 38.22), (125, 39.00, 13.00, 34.00),
    (178, None, None, None), (177, None, 16.37, None),
    (2060, None, 13.80, 74.80), (498, None, 9.48, 94.10),
    (423, 42.47, 16.08, 88.00), (191, 33.70, 3.30, 65.60),
    (420, 42.00, 15.00, 43.00), (165, 36.40, 10.00, 74.54),
    (210, 35.00, None, 100.00), (493, None, None, 57.20),
    (291, None, None, None), (997, 38.16, 12.29, 88.60),
]
reported = {"age": 37.8, "experience": 12.1, "pct_female": 68.9}
for idx, label in [(1, "age"), (2, "experience"), (3, "pct_female")]:
    rows = [s for s in studies if s[idx] is not None]
    unweighted = sum(s[idx] for s in rows) / len(rows)
    weighted = sum(s[idx] * s[0] for s in rows) / sum(s[0] for s in rows)
    print(f"{label}: available in {len(rows)}/14 studies, {sum(s[0] for s in rows)} teachers | "
          f"simple average of study means={unweighted:.2f} | teacher-weighted average={weighted:.2f} | "
          f"paper reports {reported[label]}")
print("Conclusion: the paper's averages equal the simple (unweighted) averages of the")
print("available study means, not teacher-weighted averages for the 6,678 teachers,")
print("and each average omits the studies with '-' in Table 2.")
