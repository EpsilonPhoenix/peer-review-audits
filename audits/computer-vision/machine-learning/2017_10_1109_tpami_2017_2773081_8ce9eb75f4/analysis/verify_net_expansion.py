"""Verify Section 4.2 network expansion vs feature extraction claim across Tables 1(a) and 2(a)."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
t3 = json.loads((root / "parsed/tables/table_3.json").read_text())
t4 = json.loads((root / "parsed/tables/table_4.json").read_text())

# Confirm raw table entries exist verbatim
assert "50.6 70.2" in t3["raw_text"]
assert "1.1 -1.4" in t3["raw_text"]
assert "51.7\n50.7 | 67.1\n70.4" in t4["raw_text"]

pairs = {
    "ImageNet->CUB":    {"lwf": (54.7, 57.7), "fe_delta": (2.3, -5.2), "net_exp": (57.0, 54.0)},
    "ImageNet->Scenes": {"lwf": (55.9, 64.5), "fe_delta": (1.2, -3.3), "net_exp": (57.0, 62.5)},
    "Places365->VOC":   {"lwf": (50.6, 70.2), "fe_delta": (1.1, -1.4), "net_exp": (51.7, 67.1)},
}

for task, d in pairs.items():
    fe_old = round(d["lwf"][0] + d["fe_delta"][0], 1)
    fe_new = round(d["lwf"][1] + d["fe_delta"][1], 1)
    ne_old, ne_new = d["net_exp"]
    diff_new = round(ne_new - fe_new, 1)
    print(f"{task:16s}: Feat.Ext=({fe_old:.1f}, {fe_new:.1f}) vs Net.Exp=({ne_old:.1f}, {ne_new:.1f}) | NetExp - FeatExt (new) = {diff_new:+.1f}")

places_fe_new = round(70.2 - 1.4, 1)
places_ne_new = 67.1
assert round(places_ne_new - places_fe_new, 1) == -1.7
print(f"Contradiction confirmed on Places365->VOC: network expansion ({places_ne_new}) is 1.7 mAP below feature extraction ({places_fe_new}).")
