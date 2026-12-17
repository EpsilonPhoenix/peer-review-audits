# Top six countries in Table 3 (Top nine most productive countries),
# with each country's continent. Saudi Arabia is in Asia; the paper
# elsewhere also lists "Middle East" separately from Asia, so both
# counts are shown. The Discussion claims these six countries come
# from six different continents.
top_six = [
    ("United States", "North America"),
    ("Canada", "North America"),
    ("Australia", "Oceania"),
    ("South Africa", "Africa"),
    ("China", "Asia"),
    ("Saudi Arabia", "Asia"),
]
continents = sorted({c for _, c in top_six})
print("top six countries:", [name for name, _ in top_six])
print("distinct continents (Saudi Arabia in Asia):", continents, "=", len(continents))
regions = sorted({("Middle East" if name == "Saudi Arabia" else c) for name, c in top_six})
print("distinct regions (Middle East counted separately):", regions, "=", len(regions))
print("Claim of 6 different continents holds under either counting:", len(continents) == 6 or len(regions) == 6)
