# Numbers hardcoded from the paper's COCO minival ablation tables.
# Table 3 model names, Table 4 RefineNet designs, Table 5 connection choices,
# Table 6 mined-count sweep, and Table 7 loss combinations.
table3_models = [
    "1-stage hourglass", "2-stage hourglass", "8-stage hourglass",
    "ResNet-50", "ResNet-50 + dilation(res5)", "ResNet-50 + dilation(res4-5)",
    "ResNet-50 + dilation(res3-5)", "GlobalNet only", "CPN*", "CPN",
]
table4_models = [
    "GlobalNet only", "GlobalNet + Concat",
    "GlobalNet + 1 bottleneck +Concat", "ours (CPN)",
]
table5_labels = ["C2", "C2~C3", "C2~C4", "C2~C5"]
table6_ap = {6: 68.8, 8: 69.4, 10: 69.0, 12: 69.0, 14: 69.0, 17: 68.6}
table7_rows = [
    ("no GlobalNet loss", "L2 loss", 68.2),
    ("L2 loss", "L2 loss", 68.6),
    ("no GlobalNet loss", "L2 loss*", 68.5),
    ("L2 loss", "L2 loss*", 69.4),
    ("L2 loss*", "L2 loss*", 69.1),
]
all_labels = (
    table3_models + table4_models + table5_labels
    + [f"{g} + {r}" for g, r, _ in table7_rows]
)
ohem_rows = [x for x in all_labels if "OHEM" in x]
print(f"Scope table rows/labels checked (Tables 3-7): {len(all_labels)}")
print(f"Rows naming an OHEM pose-loss comparator: {len(ohem_rows)}")
print(f"Table 6 mined counts checked: {sorted(table6_ap)}")
print(f"Supported mining gain vs ordinary L2 loss (69.4 - 68.6): {69.4 - 68.6:.1f} AP")
print("OHEM accuracy difference computable from Tables 3-7: undefined (no OHEM AP reported)")
