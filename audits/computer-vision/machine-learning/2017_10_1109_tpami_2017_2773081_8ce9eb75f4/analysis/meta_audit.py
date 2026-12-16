import json
import sympy as sp

# 1. Cross-check Table 1(a), 1(b), 1(c), Table 2(a), Table 2(b)
t1a = {
    "ImageNet->VOC":    {"LwF": (56.2, 76.1), "FT": (-0.9, -0.3), "LFL": (0.0, -0.4), "FT_FC": (0.5, -0.7), "FE": (0.8, -0.5), "JT": (0.7, -0.2)},
    "ImageNet->CUB":    {"LwF": (54.7, 57.7), "FT": (-3.8, -0.7), "LFL": (-1.9, -2.6), "FT_FC": (0.2, -3.9), "FE": (2.3, -5.2), "JT": (0.6, -1.1)},
    "ImageNet->Scenes": {"LwF": (55.9, 64.5), "FT": (-2.0, -0.8), "LFL": (-0.3, -0.9), "FT_FC": (0.6, -2.1), "FE": (1.2, -3.3), "JT": (0.5, -0.6)},
    "Places365->VOC":   {"LwF": (50.6, 70.2), "FT": (-2.2, 0.1),  "LFL": (0.2, -0.7), "FT_FC": (0.5, -1.3), "FE": (1.1, -1.4), "JT": (0.7, -0.0)},
    "Places365->CUB":   {"LwF": (47.9, 34.8), "FT": (-4.6, 1.0),  "LFL": (0.7, -1.7), "FT_FC": (1.8, -4.9), "FE": (3.8, -12.3),"JT": (2.3, 1.5)},
    "Places365->Scenes":{"LwF": (50.9, 75.2), "FT": (-2.1, -1.7), "LFL": (-0.2, -0.5), "FT_FC": (0.3, -1.1), "FE": (0.8, -1.7), "JT": (0.3, -0.3)},
    "ImageNet->MNIST":  {"LwF": (49.8, 99.3), "FT": (-2.8, 0.0),  "LFL": (-2.9, -0.6), "FT_FC": (7.0, -0.2), "FE": (7.3, -0.8), "JT": (7.2, -0.0)},
}

t1b = {
    "Places365->VOC_test": {"LwF": (50.6, 73.7), "FT": (-2.1, 0.1), "FE": (1.3, -2.3), "JT": (0.9, -0.1)}
}

t1c = {
    "VGG_ImageNet->CUB":    {"LwF": (60.6, 72.5), "FT": (-9.9, 0.6), "LFL": (0.3, -2.8), "FT_FC": (3.2, -6.7), "FE": (8.2, -8.6), "JT": (8.0, 2.5)},
    "VGG_ImageNet->Scenes": {"LwF": (66.8, 74.9), "FT": (-4.1, -0.3),"LFL": (-0.0, -2.1),"FT_FC": (1.4, -2.4), "FE": (1.9, -5.1), "JT": (4.1, 1.5)},
}

t2a = {
    "ImageNet->CUB":    {"LwF": (54.7, 57.7), "last_hid": (54.7, 56.2), "2nd_last": (54.6, 57.1), "net_exp": (57.0, 54.0), "net_exp_LwF": (54.4, 57.0), "FT_10pct": (52.2, 54.9)},
    "ImageNet->Scenes": {"LwF": (55.9, 64.5), "last_hid": (55.7, 65.0), "2nd_last": (55.8, 64.2), "net_exp": (57.0, 62.5), "net_exp_LwF": (55.7, 63.9), "FT_10pct": (54.8, 62.7)},
    "Places365->VOC":   {"LwF": (50.6, 70.2), "last_hid": (50.7, 70.6), "2nd_last": (50.8, 70.5), "net_exp": (51.7, 67.1), "net_exp_LwF": (50.7, 70.4), "FT_10pct": (49.3, 69.5)},
}

t2b = {
    "ImageNet->CUB":    {"LwF": (54.7, 57.7), "FT": (50.9, 57.0), "LFL": (52.8, 55.1), "LwF_nw": (53.5, 59.9), "FT_nw": (42.5, 59.8), "LFL_nw": (52.5, 55.3)},
    "ImageNet->Scenes": {"LwF": (55.9, 64.5), "FT": (53.9, 63.8), "LFL": (55.5, 63.6), "LwF_nw": (55.2, 64.9), "FT_nw": (49.8, 63.9), "LFL_nw": (55.4, 63.0)},
    "Places365->VOC":   {"LwF": (50.6, 70.2), "FT": (48.4, 70.3), "LFL": (50.8, 69.5), "LwF_nw": (50.4, 70.0), "FT_nw": (42.3, 70.0), "LFL_nw": (50.6, 69.1)},
}

print("=== Implied Original (Feature Extraction) Old-Task Accuracies ===")
for k, v in t1a.items():
    fe_old = round(v["LwF"][0] + v["FE"][0], 2)
    fe_new = round(v["LwF"][1] + v["FE"][1], 2)
    print(f"AlexNet {k:20s}: FE old = {fe_old:.1f}, FE new = {fe_new:.1f}")
for k, v in t1b.items():
    fe_old = round(v["LwF"][0] + v["FE"][0], 2)
    print(f"Test    {k:20s}: FE old = {fe_old:.1f}")
for k, v in t1c.items():
    fe_old = round(v["LwF"][0] + v["FE"][0], 2)
    print(f"VGGnet  {k:20s}: FE old = {fe_old:.1f}")

print("\n=== Cross-check Table 1(a) vs Table 2(b) ===")
for task in ["ImageNet->CUB", "ImageNet->Scenes", "Places365->VOC"]:
    for m in ["FT", "LFL"]:
        t1_old = round(t1a[task]["LwF"][0] + t1a[task][m][0], 2)
        t1_new = round(t1a[task]["LwF"][1] + t1a[task][m][1], 2)
        t2_old, t2_new = t2b[task][m]
        d_old = round(t2_old - t1_old, 2)
        d_new = round(t2_new - t1_new, 2)
        print(f"{task:18s} {m:4s}: T1=({t1_old:.1f}, {t1_new:.1f}) vs T2b=({t2_old:.1f}, {t2_new:.1f}) diff=({d_old:+.1f}, {d_new:+.1f})")

print("\n=== Check Ticket 1: LwF vs FT new-task across Table 1(a)-(c) ===")
wins, losses, ties = 0, 0, 0
for name, d in list(t1a.items()) + list(t1b.items()) + list(t1c.items()):
    delta = d["FT"][1]
    res = "LwF_WIN" if delta < 0 else ("FT_WIN" if delta > 0 else "TIE")
    if delta < 0: wins += 1
    elif delta > 0: losses += 1
    else: ties += 1
    print(f"  {name:22s}: FT_new - LwF_new = {delta:+.1f} -> {res}")
print(f"Total: LwF wins={wins}, FT wins={losses}, ties={ties}")

print("\n=== Check Ticket 3: Network Expansion vs Feature Extraction ===")
for task in ["ImageNet->CUB", "ImageNet->Scenes", "Places365->VOC"]:
    fe_old = round(t1a[task]["LwF"][0] + t1a[task]["FE"][0], 2)
    fe_new = round(t1a[task]["LwF"][1] + t1a[task]["FE"][1], 2)
    ne_old, ne_new = t2a[task]["net_exp"]
    print(f"  {task:18s}: NE=({ne_old:.1f}, {ne_new:.1f}) vs FE=({fe_old:.1f}, {fe_new:.1f}) | diff_new={ne_new - fe_new:+.1f}")

print("\n=== Check Ticket 2: Eq (2) vs Eq (3) ===")
p1, q1 = sp.symbols('p1 q1', positive=True)
H_pq = -(p1*sp.log(q1) + (1-p1)*sp.log(1-q1))
eq2 = -H_pq
eq3 = -(p1*sp.log(q1) + (1-p1)*sp.log(1-q1))
print("Eq2 + Eq3 =", sp.simplify(eq2 + eq3))
print("d2(Eq2)/dq1^2 at p1=q1=0.7:", float(sp.diff(eq2, q1, 2).subs({p1: 0.7, q1: 0.7})))
print("d2(Eq3)/dq1^2 at p1=q1=0.7:", float(sp.diff(eq3, q1, 2).subs({p1: 0.7, q1: 0.7})))

print("\n=== Check Appendix B class splits ===")
voc_transport = ["aeroplane", "bicycle", "boat", "bus", "car", "motorbike"]
voc_animals = ["bird", "cat", "cow", "dog", "horse", "person", "sheep", "train"]
voc_objects = ["bottle", "chair", "diningtable", "pottedplant", "sofa", "tvmonitor"]
print(f"VOC counts: transport={len(voc_transport)}, animals={len(voc_animals)}, objects={len(voc_objects)}, total={len(voc_transport)+len(voc_animals)+len(voc_objects)}")
print("Note: 'train' is in VOC Animals!")

scene_large = ["airport_inside", "auditorium", "casino", "church_inside", "cloister", "concert_hall", "greenhouse", "grocerystore", "inside_bus", "inside_subway", "library", "lobby", "mall", "movietheater", "museum", "poolinside", "subway", "trainstation", "warehouse", "winecellar"]
scene_med = ["bakery", "bar", "bookstore", "bowling", "buffet", "classroom", "clothingstore", "computerroom", "deli", "fastfood_restaurant", "florist", "gameroom", "gym", "jewelleryshop", "kindergarden", "laboratorywet", "laundromat", "locker_room", "meeting_room", "office", "pantry", "restaurant", "shoeshop", "toystore", "videostore"]
scene_small = ["artstudio", "bathroom", "bedroom", "children_room", "closet", "corridor", "dentaloffice", "dining_room", "elevator", "garage", "hairsalon", "hospitalroom", "kitchen", "livingroom", "nursery", "operating_room", "prisoncell", "restaurant_kitchen", "stairscase", "studiomusic", "tv_studio", "waitingroom"]
print(f"Scene counts: large={len(scene_large)}, med={len(scene_med)}, small={len(scene_small)}, total={len(scene_large)+len(scene_med)+len(scene_small)}")
