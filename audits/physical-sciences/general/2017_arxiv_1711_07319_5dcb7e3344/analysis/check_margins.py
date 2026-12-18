# Numbers hardcoded from the paper's COCO minival ablation tables.
# Table 4 RefineNet designs, Table 5 connection choices, Table 6 mined-count sweep.
refinenet_designs = {
    "GlobalNet + Concat": 68.5,
    "GlobalNet + 1 bottleneck +Concat": 69.2,
    "ours (CPN)": 69.4,
}
connections = {"C2": 68.3, "C2~C3": 68.4, "C2~C4": 69.1, "C2~C5": 69.4}
table6_ap = {6: 68.8, 8: 69.4, 10: 69.0, 12: 69.0, 14: 69.0, 17: 68.6}
print(f"M=8 margin over next-best mined counts (69.4 - 69.0): {69.4 - 69.0:.1f} AP")
print(f"Chosen design margin over 1-bottleneck design (69.4 - 69.2): {69.4 - 69.2:.1f} AP")
print(f"First added-level margin, C2~C3 minus C2 (68.4 - 68.3): {68.4 - 68.3:.1f} AP")
print(
    "Options compared on the same minival set: "
    f"{len(table6_ap)} mined counts, {len(connections)} connection choices, "
    f"{len(refinenet_designs)} RefineNet designs"
)
print(f"Larger checked gains: RefineNet without mining (68.6 - 66.6): {68.6 - 66.6:.1f} AP")
print(f"Larger checked gains: mining vs ordinary L2 loss (69.4 - 68.6): {69.4 - 68.6:.1f} AP")
