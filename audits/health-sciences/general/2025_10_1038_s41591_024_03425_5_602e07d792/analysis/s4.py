# Methods Round 1 participants: 56 invited, 26 completed
invited = 56
completed = 26
known_geography = 14 + 5 + 2 + 1 + 1  # North America, Europe, Asia, South America, Australasia
missing_country = 3
print(f"Response rate: {completed}/{invited} = {100*completed/invited:.1f}%")
print(f"Geography known + missing: {known_geography} + {missing_country} = {known_geography+missing_country}")
print(f"North America share of all completers: {100*14/completed:.1f}%")
print(f"North America share of known geography: {100*14/known_geography:.1f}%")
print(f"Missing country share: {100*missing_country/completed:.1f}%")
print(f"AI/ML/clinical informatics/NLP field: 20/{completed} = {100*20/completed:.1f}% (reported rounded as 77%)")
print(f"Healthcare field selected: 14/{completed} = {100*14/completed:.1f}%")
