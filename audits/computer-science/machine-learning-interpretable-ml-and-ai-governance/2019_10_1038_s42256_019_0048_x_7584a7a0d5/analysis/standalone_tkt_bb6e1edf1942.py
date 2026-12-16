# Rudin (2019) p.6: prose vs Figure 3 and Table 1.
# Prose: "involving only age and number of past crimes".
# Figure 3 Rule 1: "age between 18-20 and sex is male".
CLAIMED = {"age", "priors"}
FIG3_FEATURES = {"age", "priors", "sex"}  # Rule 1 adds sex
TABLE1 = "only age, priors, (optional) gender"


def predict(age, sex, priors):
    if 18 <= age <= 20 and sex == "male":
        return "predict arrest (within 2 years)"
    if 21 <= age <= 23 and 2 <= priors <= 3:
        return "predict arrest (within 2 years)"
    if priors > 3:
        return "predict arrest (within 2 years)"
    return "predict no arrest"


male = predict(19, "male", 0)
female = predict(19, "female", 0)
assert male != female  # same age/priors, only sex differs
assert FIG3_FEATURES - CLAIMED == {"sex"}
assert "gender" in TABLE1
print(f"claimed features (p.6 prose): {sorted(CLAIMED)}")
print(f"Figure 3 features: {sorted(FIG3_FEATURES)}")
print(f"Table 1 CORELS row: {TABLE1!r}")
print(f"age=19, priors=0, male -> {male}")
print(f"age=19, priors=0, female -> {female}")
print("Sex is in Figure 3 but absent from the prose claim: contradiction.")
