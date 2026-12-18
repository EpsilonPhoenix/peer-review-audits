# Hardcoded excerpts/counts from the paper Methods and Table 3.
# Screening reliability is reported with Cohen's Kappa values 0.9 and 0.83.
# The thematic-analysis sentence reports two coders but no agreement statistic.
screening_text = "Inter-rater reliability, assessed using Cohen's Kappa, indicated near-perfect agreement for title/abstract screening (0.9) and full-text review (0.83)."
thematic_text = "two coders performed an inductive thematic analysis to identify prevalent themes in user feedback and summarized these themes narratively."
terms = ["kappa", "cohen", "agreement", "reliability", "disagreement", "consensus", "third reviewer"]
print(f"screening_mentions_reliability_term={any(t in screening_text.lower() for t in terms)}")
print(f"thematic_mentions_reliability_term={any(t in thematic_text.lower() for t in terms)}")
# Table 3 theme study-counts (n) for sub-themes/themes, hardcoded from Table 3.
positive_n = [5, 2, 2, 2, 1, 1, 3, 3, 3, 2, 1]
negative_n = [8, 3, 2, 2, 1, 1, 1]
all_n = positive_n + negative_n
print(f"table3_themes_counted={len(all_n)} themes_with_n_le_2={sum(1 for x in all_n if x <= 2)} themes_with_n_eq_1={sum(1 for x in all_n if x == 1)}")
