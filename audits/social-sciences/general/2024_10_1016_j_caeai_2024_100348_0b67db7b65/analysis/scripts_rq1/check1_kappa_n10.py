# Hardcoded from Table 1 of Jin et al.: (theme, N universities, reported Kappa)
# Section 3.2 states the two researchers "independently code the ten policy documents".
themes = [
    ("Compatibility: Academic Integrity and Ethical Use of AI", 40, 1.00),
    ("Compatibility: Enhancing Teaching and Learning", 38, 0.79),
    ("Compatibility: Fostering AI Literacy and Skills for the Future", 33, 0.68),
    ("Compatibility: Information Security and Data Privacy", 25, 0.83),
    ("Compatibility: Support for Diverse Educational Needs and Equity", 10, 0.82),
    ("Trialability: Integrating AI into Educational Practice", 40, 1.00),
    ("Trialability: Critical Evaluation and Human-Centric Perspectives and Competencies", 39, 0.66),
    ("Trialability: Transparency and Privacy", 38, 0.64),
    ("Trialability: Policy Communication", 36, 0.88),
    ("Trialability: Assessment Design and Authentic Assessments", 35, 0.72),
    ("Observability: Continuous Evaluation", 5, 0.80),
    ("Observability: Collaboration and Discussion", 4, 0.68),
    ("Observability: Ongoing Monitoring", 3, 0.72),
]

def kappa(a, b, c, d):
    n = a + b + c + d
    p_observed = (a + d) / n
    p_rater1_pos = (a + b) / n
    p_rater2_pos = (a + c) / n
    p_expected = p_rater1_pos * p_rater2_pos + (1 - p_rater1_pos) * (1 - p_rater2_pos)
    if p_expected == 1.0:
        return None
    return (p_observed - p_expected) / (1 - p_expected)

# Every possible two-rater, present/absent table for 10 documents.
n = 10
achievable = set()
for a in range(n + 1):
    for b in range(n + 1 - a):
        for c in range(n + 1 - a - b):
            d = n - a - b - c
            k = kappa(a, b, c, d)
            if k is not None:
                achievable.add(round(k, 2))

unattainable = [(name, N, k) for name, N, k in themes if k not in achievable]
attainable = [(name, N, k) for name, N, k in themes if k in achievable]

print(f"Reliability documents stated in Section 3.2: {n}")
print(f"RQ1 themes in Table 1: {len(themes)}")
print(f"Themes whose reported Kappa cannot occur for 10 documents (to 2 dp): {len(unattainable)} of {len(themes)}")
for name, N, k in unattainable:
    print(f"  unattainable at n=10: {name} (N={N}, Kappa={k:.2f})")
print(f"Themes whose Kappa can occur at n=10: {len(attainable)}")
for name, N, k in attainable:
    print(f"  attainable at n=10: {name} (N={N}, Kappa={k:.2f})")

# The two universal themes (N=40): if both raters mark all 40 present, there are no absent cases.
p_observed = 40 / 40
p_expected = 1.0 * 1.0 + 0.0 * 0.0
print(f"Universal theme at n=40: observed agreement={p_observed:.2f}, chance agreement={p_expected:.2f}, 1-chance={1-p_expected:.2f} (Kappa is 0/0, undefined)")
