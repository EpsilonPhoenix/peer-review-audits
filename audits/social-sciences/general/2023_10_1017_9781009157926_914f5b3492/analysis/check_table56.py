# Standalone check: Table 5.6 (p.566) congestion-charge citations vs the
# Chapter 5 reference-list titles printed in the same chapter.
# All inputs are hardcoded from the paper; no files are read.
cell = "Congestion charges (Pearson-Stuttard et al. 2017; Shangguan et al. 2019)"
references = {
    "Pearson-Stuttard et al. 2017": (
        "Comparing effectiveness of mass media campaigns with price "
        "reductions targeting fruit and vegetable intake on US "
        "cardiovascular disease mortality and race disparities"
    ),
    "Shangguan et al. 2019": (
        "A Meta-Analysis of Food Labeling Effects on Consumer Diet "
        "Behaviors and Industry Practices"
    ),
}
transport_keywords = ["congestion", "transport", "walking", "cycling", "car use", "mobility"]
food_keywords = ["fruit", "vegetable", "diet", "food labeling"]
print("Cell:", cell)
for author, title in references.items():
    t = title.lower()
    print(author + " title:", title)
    print(author + " transport hits:", [k for k in transport_keywords if k in t])
    print(author + " food/diet hits:", [k for k in food_keywords if k in t])
print("Result: neither cited title mentions congestion charging or transport; both are about food/diet.")
