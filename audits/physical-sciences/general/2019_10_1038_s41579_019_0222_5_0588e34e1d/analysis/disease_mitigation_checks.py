"""Standalone arithmetic checks for the disease-and-mitigation scope.
All numbers below are hardcoded from the paper text / Table 1 and from the
abstracts of the cited sources checked during the audit. No local files read.
"""
# Table 1: diseases per transmission category (publisher table spans the
# climatic-factor and transmission-parameter cells over each category)
categories = {
    "Vector-borne": ["West Nile virus", "Malaria", "Dengue fever", "Lyme disease"],
    "Waterborne": ["Cholera", "Non-cholera Vibrio spp.", "Cryptosporidium spp.", "Rotavirus"],
    "Airborne": ["Influenza", "Hantavirus", "Coccidioidomycosis"],
    "Foodborne": ["Salmonella spp.", "Campylobacter spp."],
}
print("Table 1 diseases per category:", {k: len(v) for k, v in categories.items()})
print("Table 1 total example diseases:", sum(len(v) for v in categories.values()))

def ref_range(a, b=None):
    return list(range(a, (b or a) + 1))

table_refs = {
    "Vector-borne (West Nile row)": ref_range(273, 276),
    "Waterborne (Cholera row)": [244] + ref_range(277, 279),
    "Airborne (Influenza row)": ref_range(280, 284),
    "Foodborne (Salmonella row)": [239, 240],
}
for k, v in table_refs.items():
    print(k, "refs", v, "count =", len(v))

# References 221-284 all present as numbered entries in the paper bibliography
print("Bibliography entries 221-284 inclusive:", 284 - 221 + 1)

# Percentage ranges stated in the scoped sections must lie in [0, 100]
for lo, hi, label in [(80, 100, "sea-star decline"), (2, 4, "antibiotic resistance, main range")]:
    print(label, lo, "-", hi, "% within 0-100:", 0 <= lo <= hi <= 100)

# Antibiotic-resistance source values per 10 degC (MacFadden et al. abstract):
# E. coli 4.2%, K. pneumoniae 2.2%, S. aureus 2.7% -> review rounds to 2-4%
src = [4.2, 2.2, 2.7]
print("Antibiotic source range:", min(src), "-", max(src),
      "-> rounded whole-percent range:", round(min(src)), "-", round(max(src)),
      "; implied per-degree main range:", round(min(src)) / 10, "-", round(max(src)) / 10)

# Constructed-wetlands source value (Liu et al. abstract): 6.7% of gasoline
print("Wetlands 6.7% rounds to:", round(6.7), "% (review states 7%)")

# Period lengths stated in the scoped sections
print("2013-2015 inclusive years:", 2015 - 2013 + 1)
print("1960 to Bebber et al. 2013 assessment is a multi-decadal window; review states '>600' pests/pathogens")
