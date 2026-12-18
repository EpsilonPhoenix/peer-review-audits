# Percentages and constructs exactly as worded in the workforce substitution passage
# (Challenges of AI related to the public sector, AI society subsection).
estimates = [
    ("workers concerned about a potential job loss (PwC, Brown et al. 2018)", 100 / 3),
    ("jobs endangered (PwC, Hawksworth et al. 2017)", 100 / 3),
    ("occupations or workforce activities that could be automated and are at risk (Oxford / McKinsey)", 50.0),
    ("job elimination within 15 years, lower bound (Lever 2017)", 80.0),
    ("job elimination within 15 years, upper bound (Lever 2017)", 90.0),
]
lower = min(value for _, value in estimates)
upper = max(value for _, value in estimates)
distinct_constructs = 4  # concerned, endangered, could be automated / at risk, eliminated
for label, value in estimates:
    print(f"{label}: {value:.2f}%")
print(f"range_width_percentage_points={upper - lower:.2f}")
print(f"upper_to_lower_ratio={upper / lower:.2f}")
print(f"distinct_constructs={distinct_constructs}")
print("concern_or_automatability_is_not_realised_job_elimination")
