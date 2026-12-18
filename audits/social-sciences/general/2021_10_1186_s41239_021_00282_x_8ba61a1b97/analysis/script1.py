# Numbers hardcoded from the paper:
# Appendix J (Table 25): total n = 282, LMS n = 117, reported 41.8%
# Section 3.3 text: LMS reported as 41.5%
n_lms = 117
n_total = 282
reported_table_pct = 41.8
reported_text_pct = 41.5
correct_pct = n_lms / n_total * 100
print(f"LMS: {n_lms}/{n_total} = {correct_pct:.4f}% rounds to {round(correct_pct, 1)}%")
print(f"Appendix table reports {reported_table_pct}%; main text reports {reported_text_pct}%")
print(f"Table error: {reported_table_pct - round(correct_pct, 1):.1f} percentage points")
