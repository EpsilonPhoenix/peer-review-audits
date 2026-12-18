# Theme lists hardcoded exactly as printed in the paper.
# Section 3 lists five numbered themes; Section 6 (Conclusion) says
# "five key themes" and then lists semicolon-separated items.
section3_themes = [
    "Applications of AI in HRM",
    "Collective Intelligence (i.e., AI-human collaboration)",
    "AI and employment",
    "Drivers to AI adoption",
    "Barriers to AI adoption",
]
conclusion_list_as_printed = (
    "AI applications in HRM; collective intelligence; "
    "AI employment and skills; AI drivers and barriers to adoption."
)
conclusion_items = [x.strip() for x in conclusion_list_as_printed.rstrip(".").split(";")]

print(f"themes_listed_in_Section3={len(section3_themes)}")
for i, t in enumerate(section3_themes, 1):
    print(f"  Section3_{i}: {t}")
print(f"items_listed_in_Conclusion_after_saying_five_key_themes={len(conclusion_items)}")
for i, t in enumerate(conclusion_items, 1):
    print(f"  Conclusion_{i}: {t}")
merged = [x for x in conclusion_items if "drivers" in x.lower() and "barriers" in x.lower()]
print(f"conclusion_items_merging_drivers_and_barriers={len(merged)} {merged}")
