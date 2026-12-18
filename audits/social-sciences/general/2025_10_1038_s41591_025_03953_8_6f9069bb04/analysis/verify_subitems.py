import re
# Item labels transcribed from Table 2 (The STARD-AI checklist) in the paper.
# "*" marks a new item and the dagger marks a modified item, per the Table 2 footnote.
# Labels containing a letter after the number (for example "15a") are sub-items.
items = [
    "1\u2020", "2", "3\u2020", "4", "5", "6*", "7\u2020", "8", "9", "10",
    "11*", "12*", "13*", "14*", "15a", "15b*", "15c", "15d*",
    "16a", "16b", "16c", "17a", "17b", "18", "19", "20", "21", "22", "23*",
    "24", "25\u2020", "26a", "26b", "27", "28*", "29*",
    "30", "31", "32", "33", "34", "35*", "36", "37", "38", "39*", "40a*", "40b*",
]
subitems = [x for x in items if re.search(r"\d+[a-z]", x)]
new_items = [x for x in items if "*" in x]
new_lettered = [x for x in new_items if re.search(r"\d+[a-z]", x)]
new_main = [x for x in new_items if not re.search(r"\d+[a-z]", x)]
print(f"total_entries={len(items)}")
print(f"lettered_subitems={len(subitems)}:{','.join(subitems)}")
print(f"new_items_total={len(new_items)}")
print(f"new_main_numbered={len(new_main)}:{','.join(new_main)}")
print(f"new_lettered_subitems={len(new_lettered)}:{','.join(new_lettered)}")
print("discussion_claim_subitems=14")
print(f"claim_minus_table_lettered={14 - len(subitems)}")
print(f"implied_additions_10_plus_14={10 + 14} actual_new_items={len(new_items)}")
