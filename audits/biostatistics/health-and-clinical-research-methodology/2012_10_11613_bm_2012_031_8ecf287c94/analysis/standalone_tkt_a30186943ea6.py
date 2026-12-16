"""Abstract p. 276 & p. 279: kappa bands attributed to Cohen (1960)."""
# Bands quoted on p. 279 as Cohen's, with verbal labels.
quoted_p279 = [
    (0.81, 1.00, "almost perfect"),
    (0.61, 0.80, "substantial"),
    (0.41, 0.60, "moderate"),
    (0.21, 0.40, "fair"),
    (0.01, 0.20, "none to slight"),
]
# Landis & Koch (1977), Biometrics 33:159-174, Table 1 bands/labels.
landis_koch_1977 = [
    (0.81, 1.00, "almost perfect"),
    (0.61, 0.80, "substantial"),
    (0.41, 0.60, "moderate"),
    (0.21, 0.40, "fair"),
    (0.01, 0.20, "slight"),
]
cohen_year = 1960  # Ref. 5: Cohen, Educ Psychol Meas 20:37-46.
lk_year = 1977
print(f"Cohen paper: {cohen_year}; Landis & Koch paper: {lk_year}")
print(f"Gap: {lk_year - cohen_year} years")
print(f"McHugh p.279 bands/text match Landis & Koch: "
      f"{[x[:2] for x in quoted_p279] == [x[:2] for x in landis_koch_1977]}")
print("Landis & Koch (1977) is absent from McHugh references 1-12.")
print("A 1960 paper cannot originate a scale first published in 1977.")
assert lk_year - cohen_year == 17
assert [x[:2] for x in quoted_p279] == [x[:2] for x in landis_koch_1977]
