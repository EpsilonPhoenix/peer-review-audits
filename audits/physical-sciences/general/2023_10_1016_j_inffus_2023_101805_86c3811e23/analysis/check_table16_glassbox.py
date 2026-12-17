# Section 10 text: "Interpretable-by-design methods include approaches such as
# LR, DT, decision rules, or kNN models" (LR = linear/logistic regression,
# DT = decision tree). Table 16 Model type columns are Glass box then Black-box.
# Table 16 rows extracted (glass_box, black_box) tick booleans:
table16_rows = {
    "Decision Tree": (False, True),
    "Decision Rule List": (False, True),
    "Linear/Logistic Regression": (False, True),
    "Explainable Boosting": (False, True),
}
named_interpretable = ["Decision Tree", "Decision Rule List", "Linear/Logistic Regression"]
contradictions = [m for m in named_interpretable if table16_rows[m] == (False, True)]
print(f"Named interpretable-by-design methods checked = {len(named_interpretable)}")
for m in named_interpretable:
    glass, black = table16_rows[m]
    print(f"{m}: Glass box tick = {glass}, Black-box tick = {black}")
print(f"Contradictions (interpretable-by-design but ticked black-box only) = {len(contradictions)}: {contradictions}")
print(f"Explainable Boosting same pattern (Glass, Black) = {table16_rows['Explainable Boosting']}")
