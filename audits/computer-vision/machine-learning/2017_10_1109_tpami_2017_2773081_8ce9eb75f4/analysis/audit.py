"""Comprehensive mathematical and numerical audit for Learning without Forgetting (Li & Hoiem, TPAMI 2017)."""
import math
import sympy as sp
import numpy as np

print("=" * 72)
print("1. SYMBOLIC VERIFICATION OF EQUATIONS (1)-(4)")
print("=" * 72)

# Verify Eq. (2) vs Eq. (3): Cross-entropy sign contradiction
p1, p2, q1, q2 = sp.symbols("p1 p2 q1 q2", positive=True)
# Standard Shannon cross-entropy H(p, q) = -sum_i p_i log q_i
H_pq = -(p1 * sp.log(q1) + p2 * sp.log(q2))
eq2_literal = -H_pq  # L_old = -H(y'_o, \hat{y}'_o)
eq3_literal = -(p1 * sp.log(q1) + p2 * sp.log(q2))  # -\sum y'_o log \hat{y}'_o

diff_eq2_eq3 = sp.simplify(eq2_literal - eq3_literal)
print(f"Standard cross-entropy H(p, q)  = {H_pq}")
print(f"Eq. (2) literal -H(p, q)        = {eq2_literal}")
print(f"Eq. (3) literal -sum p log q    = {eq3_literal}")
print(f"Eq. (2) - Eq. (3)               = {diff_eq2_eq3}")

# Numeric test with a valid probability distribution
vals = {p1: sp.Rational(7, 10), p2: sp.Rational(3, 10), q1: sp.Rational(6, 10), q2: sp.Rational(4, 10)}
print(f"Numeric check (p=[0.7,0.3], q=[0.6,0.4]):")
print(f"  Eq. (2) = -H(p,q)       = {float(eq2_literal.subs(vals)):.6f} (NEGATIVE!)")
print(f"  Eq. (3) = -sum p log q  = {float(eq3_literal.subs(vals)):.6f} (POSITIVE)")
# Check minimum of Eq. (2) vs Eq. (3) over q1 in (0,1), q2=1-q1
q = sp.Symbol("q", positive=True)
eq3_1d = -(sp.Rational(7, 10) * sp.log(q) + sp.Rational(3, 10) * sp.log(1 - q))
eq2_1d = -eq3_1d
d_eq3 = sp.diff(eq3_1d, q)
d2_eq3 = sp.diff(d_eq3, q)
crit = sp.solve(d_eq3, q)[0]
print(f"  Stationary point of Eq. (3): q* = {crit}, d2/dq2(Eq.3) = {float(d2_eq3.subs(q, crit)):.4f} (>0, MIN)")
print(f"  Stationary point of Eq. (2): q* = {crit}, d2/dq2(Eq.2) = {float((-d2_eq3).subs(q, crit)):.4f} (<0, MAX!)")
print(f"  => Minimizing Eq. (2) literally pushes q -> 0 or 1 (L -> -inf), opposite of preserving outputs!")

# Verify Eq. (4): Equivalence of (y_o^(i))^(1/T) / sum_j (y_o^(j))^(1/T) to softmax(z/T)
z1, z2, z3, T = sp.symbols("z1 z2 z3 T", real=True, positive=True)
Z = sp.exp(z1) + sp.exp(z2) + sp.exp(z3)
y1, y2, y3 = sp.exp(z1) / Z, sp.exp(z2) / Z, sp.exp(z3) / Z
y1_prime = (y1 ** (1 / T)) / (y1 ** (1 / T) + y2 ** (1 / T) + y3 ** (1 / T))
softmax_z_T = sp.exp(z1 / T) / (sp.exp(z1 / T) + sp.exp(z2 / T) + sp.exp(z3 / T))
eq4_diff = sp.simplify(y1_prime - softmax_z_T)
print(f"\nEq. (4) vs softmax(z/T) symbolic difference: {eq4_diff}")
assert eq4_diff == 0, "Eq. (4) should equal softmax(z/T)"

# Check gradient of Eq. (3) w.r.t. logit \hat{z}_1
hz1, hz2 = sp.symbols("hz1 hz2", real=True)
p_t = sp.Symbol("p_t", positive=True)
qh1 = sp.exp(hz1 / T) / (sp.exp(hz1 / T) + sp.exp(hz2 / T))
qh2 = sp.exp(hz2 / T) / (sp.exp(hz1 / T) + sp.exp(hz2 / T))
L_distill = -(p_t * sp.log(qh1) + (1 - p_t) * sp.log(qh2))
grad_hz1 = sp.simplify(sp.diff(L_distill, hz1))
expected_grad = (qh1 - p_t) / T
assert sp.simplify(grad_hz1 - expected_grad) == 0
print(f"Gradient dL_old/d(z_hat_1) = {grad_hz1} (scales as 1/T; Hinton et al. multiply by T^2 when varying T)")

print("\n" + "=" * 72)
print("2. TABLE 1(a)-(c) AND TABLE 2(a)-(b) ARITHMETIC & CONSISTENCY AUDIT")
print("=" * 72)

# Table 1(a): AlexNet validation (LwF absolute, others relative to LwF)
t1a_tasks = [
    "ImageNet->VOC",
    "ImageNet->CUB",
    "ImageNet->Scenes",
    "Places365->VOC",
    "Places365->CUB",
    "Places365->Scenes",
    "ImageNet->MNIST",
]
t1a_lwf = {
    "ImageNet->VOC":     (56.2, 76.1),
    "ImageNet->CUB":     (54.7, 57.7),
    "ImageNet->Scenes":  (55.9, 64.5),
    "Places365->VOC":    (50.6, 70.2),
    "Places365->CUB":    (47.9, 34.8),
    "Places365->Scenes": (50.9, 75.2),
    "ImageNet->MNIST":   (49.8, 99.3),
}
t1a_deltas = {
    "Fine-tuning": {
        "ImageNet->VOC":     (-0.9, -0.3),
        "ImageNet->CUB":     (-3.8, -0.7),
        "ImageNet->Scenes":  (-2.0, -0.8),
        "Places365->VOC":    (-2.2,  0.1),
        "Places365->CUB":    (-4.6,  1.0),
        "Places365->Scenes": (-2.1, -1.7),
        "ImageNet->MNIST":   (-2.8,  0.0),
    },
    "LFL": {
        "ImageNet->VOC":     ( 0.0, -0.4),
        "ImageNet->CUB":     (-1.9, -2.6),
        "ImageNet->Scenes":  (-0.3, -0.9),
        "Places365->VOC":    ( 0.2, -0.7),
        "Places365->CUB":    ( 0.7, -1.7),
        "Places365->Scenes": (-0.2, -0.5),
        "ImageNet->MNIST":   (-2.9, -0.6),
    },
    "Fine-tune FC": {
        "ImageNet->VOC":     ( 0.5, -0.7),
        "ImageNet->CUB":     ( 0.2, -3.9),
        "ImageNet->Scenes":  ( 0.6, -2.1),
        "Places365->VOC":    ( 0.5, -1.3),
        "Places365->CUB":    ( 1.8, -4.9),
        "Places365->Scenes": ( 0.3, -1.1),
        "ImageNet->MNIST":   ( 7.0, -0.2),
    },
    "Feat. Extraction": {
        "ImageNet->VOC":     ( 0.8, -0.5),
        "ImageNet->CUB":     ( 2.3, -5.2),
        "ImageNet->Scenes":  ( 1.2, -3.3),
        "Places365->VOC":    ( 1.1, -1.4),
        "Places365->CUB":    ( 3.8, -12.3),
        "Places365->Scenes": ( 0.8, -1.7),
        "ImageNet->MNIST":   ( 7.3, -0.8),
    },
    "Joint Training": {
        "ImageNet->VOC":     ( 0.7, -0.2),
        "ImageNet->CUB":     ( 0.6, -1.1),
        "ImageNet->Scenes":  ( 0.5, -0.6),
        "Places365->VOC":    ( 0.7, -0.0),
        "Places365->CUB":    ( 2.3,  1.5),
        "Places365->Scenes": ( 0.3, -0.3),
        "ImageNet->MNIST":   ( 7.2, -0.0),
    },
}

# Table 1(b): Places365->VOC test set
t1b_lwf = (50.6, 73.7)
t1b_deltas = {
    "Fine-tuning":      (-2.1,  0.1),
    "Feat. Extraction": ( 1.3, -2.3),
    "Joint Training":   ( 0.9, -0.1),
}

# Table 1(c): VGGnet
t1c_lwf = {
    "ImageNet->CUB":    (60.6, 72.5),
    "ImageNet->Scenes": (66.8, 74.9),
}
t1c_deltas = {
    "Fine-tuning":      {"ImageNet->CUB": (-9.9,  0.6), "ImageNet->Scenes": (-4.1, -0.3)},
    "LFL":              {"ImageNet->CUB": ( 0.3, -2.8), "ImageNet->Scenes": (-0.0, -2.1)},
    "Fine-tune FC":     {"ImageNet->CUB": ( 3.2, -6.7), "ImageNet->Scenes": ( 1.4, -2.4)},
    "Feat. Extraction": {"ImageNet->CUB": ( 8.2, -8.6), "ImageNet->Scenes": ( 1.9, -5.1)},
    "Joint Training":   {"ImageNet->CUB": ( 8.0,  2.5), "ImageNet->Scenes": ( 4.1,  1.5)},
}

# Table 2(a): Alternative design choices (absolute)
t2a = {
    "LwF at output layer (ours)":      {"ImageNet->CUB": (54.7, 57.7), "ImageNet->Scenes": (55.9, 64.5), "Places365->VOC": (50.6, 70.2)},
    "last hidden layer":               {"ImageNet->CUB": (54.7, 56.2), "ImageNet->Scenes": (55.7, 65.0), "Places365->VOC": (50.7, 70.6)},
    "2nd last hidden (Fig. 6(a))":     {"ImageNet->CUB": (54.6, 57.1), "ImageNet->Scenes": (55.8, 64.2), "Places365->VOC": (50.8, 70.5)},
    "network expansion":               {"ImageNet->CUB": (57.0, 54.0), "ImageNet->Scenes": (57.0, 62.5), "Places365->VOC": (51.7, 67.1)},
    "network expansion + LwF":         {"ImageNet->CUB": (54.4, 57.0), "ImageNet->Scenes": (55.7, 63.9), "Places365->VOC": (50.7, 70.4)},
    "fine-tuning (10% theta_s lr)":    {"ImageNet->CUB": (52.2, 54.9), "ImageNet->Scenes": (54.8, 62.7), "Places365->VOC": (49.3, 69.5)},
}

# Table 2(b): Warmup ablation (absolute)
t2b = {
    "LwF":                      {"ImageNet->CUB": (54.7, 57.7), "ImageNet->Scenes": (55.9, 64.5), "Places365->VOC": (50.6, 70.2)},
    "Fine-tuning":              {"ImageNet->CUB": (50.9, 57.0), "ImageNet->Scenes": (53.9, 63.8), "Places365->VOC": (48.4, 70.3)},
    "LFL":                      {"ImageNet->CUB": (52.8, 55.1), "ImageNet->Scenes": (55.5, 63.6), "Places365->VOC": (50.8, 69.5)},
    "LwF (no warm-up)":         {"ImageNet->CUB": (53.5, 59.9), "ImageNet->Scenes": (55.2, 64.9), "Places365->VOC": (50.4, 70.0)},
    "fine-tuning (no warm-up)": {"ImageNet->CUB": (42.5, 59.8), "ImageNet->Scenes": (49.8, 63.9), "Places365->VOC": (42.3, 70.0)},
    "LFL (no warm-up)":         {"ImageNet->CUB": (52.5, 55.3), "ImageNet->Scenes": (55.4, 63.0), "Places365->VOC": (50.6, 69.1)},
}

# 2A: Implied original network accuracies via Feat. Extraction (should be constant per pre-trained model)
print("\n[2A] Implied Original Network Accuracies (LwF_old + Feat.Extraction_delta_old):")
for old_net, pairs in [
    ("AlexNet ImageNet (val)", ["ImageNet->VOC", "ImageNet->CUB", "ImageNet->Scenes", "ImageNet->MNIST"]),
    ("AlexNet Places365 (val)", ["Places365->VOC", "Places365->CUB", "Places365->Scenes"]),
]:
    vals_old = []
    for p in pairs:
        orig = round(t1a_lwf[p][0] + t1a_deltas["Feat. Extraction"][p][0], 2)
        vals_old.append(orig)
        print(f"  {old_net} | {p:18s}: {t1a_lwf[p][0]:.1f} + {t1a_deltas['Feat. Extraction'][p][0]:.1f} = {orig:.1f}")
    spread = round(max(vals_old) - min(vals_old), 2)
    print(f"  -> Max spread = {spread:.1f} (within +/-0.1 rounding tolerance: {spread <= 0.1})")

for p in ["ImageNet->CUB", "ImageNet->Scenes"]:
    orig = round(t1c_lwf[p][0] + t1c_deltas["Feat. Extraction"][p][0], 2)
    print(f"  VGGnet ImageNet (val)   | {p:18s}: {t1c_lwf[p][0]:.1f} + {t1c_deltas['Feat. Extraction'][p][0]:.1f} = {orig:.1f}")

# 2B: Cross-table consistency between Table 1(a) and Table 2(b)
print("\n[2B] Cross-table check: Table 1(a) implied absolute vs Table 2(b) absolute:")
for method in ["LwF", "Fine-tuning", "LFL"]:
    for task in ["ImageNet->CUB", "ImageNet->Scenes", "Places365->VOC"]:
        if method == "LwF":
            imp_old, imp_new = t1a_lwf[task]
        else:
            imp_old = round(t1a_lwf[task][0] + t1a_deltas[method][task][0], 2)
            imp_new = round(t1a_lwf[task][1] + t1a_deltas[method][task][1], 2)
        abs_old, abs_new = t2b[method][task]
        d_old = round(abs_old - imp_old, 2)
        d_new = round(abs_new - imp_new, 2)
        flag = " (ROUNDING <=0.1)" if (abs(d_old) > 0 or abs(d_new) > 0) and max(abs(d_old), abs(d_new)) <= 0.1 else (
               " *** MISMATCH! ***" if max(abs(d_old), abs(d_new)) > 0.1 else " OK")
        print(f"  {method:12s} | {task:16s}: T1a=({imp_old:.1f}, {imp_new:.1f}) vs T2b=({abs_old:.1f}, {abs_new:.1f}) diff=({d_old:+.1f}, {d_new:+.1f}){flag}")

# 2C: Check text claim on Section 4.1 (lines 720-723) vs Table 1(a), 1(b), 1(c)
print("\n[2C] Text Claim Audit: 'consistently outperforms fine-tuning, LFL, fine-tuning FC, and feature extraction except for ImageNet->MNIST and Places365->CUB using fine-tuning'")
non_wins_t1a = []
for task in t1a_tasks:
    for method in ["Fine-tuning", "LFL", "Fine-tune FC", "Feat. Extraction"]:
        delta_new = t1a_deltas[method][task][1]
        if delta_new >= 0.0:
            non_wins_t1a.append((task, method, delta_new))
print("  Table 1(a) cases where baseline >= LwF on NEW task (delta_new >= 0):")
for task, method, d in non_wins_t1a:
    print(f"    {task:18s} | {method:16s}: delta_new = {d:+.1f} (LwF={t1a_lwf[task][1]:.1f}, baseline={t1a_lwf[task][1]+d:.1f})")

print("  Table 1(b) (Places365->VOC test set) cases where baseline >= LwF on NEW task:")
for method, (d_old, d_new) in t1b_deltas.items():
    if method != "Joint Training" and d_new >= 0.0:
        print(f"    Places365->VOC test| {method:16s}: delta_new = {d_new:+.1f} (LwF={t1b_lwf[1]:.1f}, baseline={t1b_lwf[1]+d_new:.1f})")

print("  Table 1(c) (VGGnet) cases where baseline >= LwF on NEW task:")
for task in ["ImageNet->CUB", "ImageNet->Scenes"]:
    for method in ["Fine-tuning", "LFL", "Fine-tune FC", "Feat. Extraction"]:
        d_new = t1c_deltas[method][task][1]
        if d_new >= 0.0:
            print(f"    VGG {task:14s} | {method:16s}: delta_new = {d_new:+.1f} (LwF={t1c_lwf[task][1]:.1f}, baseline={t1c_lwf[task][1]+d_new:.1f})")

# 2D: Check text claim on Section 4.2 (lines 1274-1275) vs Table 2(a) & Table 1(a)
print("\n[2D] Text Claim Audit: 'Network expansion by itself performs better than feature extraction, but not as well as LwF on the new task.'")
for task in ["ImageNet->CUB", "ImageNet->Scenes", "Places365->VOC"]:
    fe_old = round(t1a_lwf[task][0] + t1a_deltas["Feat. Extraction"][task][0], 2)
    fe_new = round(t1a_lwf[task][1] + t1a_deltas["Feat. Extraction"][task][1], 2)
    ne_old, ne_new = t2a["network expansion"][task]
    lwf_old, lwf_new = t2a["LwF at output layer (ours)"][task]
    diff_new = round(ne_new - fe_new, 2)
    status = "CONTRADICTS TEXT!" if diff_new < 0 else "matches text"
    print(f"  {task:16s}: Feat.Ext=({fe_old:.1f}, {fe_new:.1f}), Net.Exp=({ne_old:.1f}, {ne_new:.1f}), LwF=({lwf_old:.1f}, {lwf_new:.1f}) | NetExp - FeatExt (new) = {diff_new:+.1f} [{status}]")

# 2E: Check text claim on Section 4.1 Places365->CUB accuracy loss (lines 938-941)
print("\n[2E] Text Claim Audit: Places365->CUB accuracy loss (8.4% FT, 3.8% LwF, 1.5% JT)")
orig_places = round(t1a_lwf["Places365->CUB"][0] + t1a_deltas["Feat. Extraction"]["Places365->CUB"][0], 2)
lwf_loss = round(orig_places - t1a_lwf["Places365->CUB"][0], 2)
ft_loss = round(orig_places - (t1a_lwf["Places365->CUB"][0] + t1a_deltas["Fine-tuning"]["Places365->CUB"][0]), 2)
jt_loss = round(orig_places - (t1a_lwf["Places365->CUB"][0] + t1a_deltas["Joint Training"]["Places365->CUB"][0]), 2)
print(f"  Orig={orig_places:.1f} -> LwF loss={lwf_loss:.1f}% (text 3.8%), FT loss={ft_loss:.1f}% (text 8.4%), JT loss={jt_loss:.1f}% (text 1.5%)")
assert (lwf_loss, ft_loss, jt_loss) == (3.8, 8.4, 1.5)

# 2F: Check Table 2(b) warm-up vs no warm-up
print("\n[2F] Warm-up vs No Warm-up comparison (Table 2(b)):")
for task in ["ImageNet->CUB", "ImageNet->Scenes", "Places365->VOC"]:
    for m_w, m_nw in [("LwF", "LwF (no warm-up)"), ("Fine-tuning", "fine-tuning (no warm-up)"), ("LFL", "LFL (no warm-up)")]:
        w_old, w_new = t2b[m_w][task]
        nw_old, nw_new = t2b[m_nw][task]
        print(f"  {task:16s} | {m_w:11s}: warm-up=({w_old:.1f}, {w_new:.1f}) vs no-warm-up=({nw_old:.1f}, {nw_new:.1f}) | gain from warm-up = ({w_old-nw_old:+.1f}, {w_new-nw_new:+.1f})")

# 2G: Check Appendix B class counts
voc_groups = {
    "Transport": ["aeroplane", "bicycle", "boat", "bus", "car", "motorbike"],
    "Animals": ["bird", "cat", "cow", "dog", "horse", "person", "sheep", "train"],
    "Objects": ["bottle", "chair", "diningtable", "pottedplant", "sofa", "tvmonitor"],
}
scenes_groups = {
    "Large rooms": ["airport_inside", "auditorium", "casino", "church_inside", "cloister", "concert_hall",
                    "greenhouse", "grocerystore", "inside_bus", "inside_subway", "library", "lobby",
                    "mall", "movietheater", "museum", "poolinside", "subway", "trainstation",
                    "warehouse", "winecellar"],
    "Medium rooms": ["bakery", "bar", "bookstore", "bowling", "buffet", "classroom", "clothingstore",
                     "computerroom", "deli", "fastfood_restaurant", "florist", "gameroom", "gym",
                     "jewelleryshop", "kindergarden", "laboratorywet", "laundromat", "locker_room",
                     "meeting_room", "office", "pantry", "restaurant", "shoeshop", "toystore", "videostore"],
    "Small rooms": ["artstudio", "bathroom", "bedroom", "children_room", "closet", "corridor",
                    "dentaloffice", "dining_room", "elevator", "garage", "hairsalon", "hospitalroom",
                    "kitchen", "livingroom", "nursery", "operating_room", "prisoncell",
                    "restaurant_kitchen", "stairscase", "studiomusic", "tv_studio", "waitingroom"],
}
print("\n[2G] Appendix B class counts:")
print(f"  VOC total classes: {sum(len(v) for v in voc_groups.values())} (expected 20); groups: { {k: len(v) for k, v in voc_groups.items()} }")
print(f"  Scenes total classes: {sum(len(v) for v in scenes_groups.values())} (expected 67); groups: { {k: len(v) for k, v in scenes_groups.items()} }")
assert sum(len(v) for v in voc_groups.values()) == 20
assert sum(len(v) for v in scenes_groups.values()) == 67
assert len(set(x for v in voc_groups.values() for x in v)) == 20
assert len(set(x for v in scenes_groups.values() for x in v)) == 67

# 2H: Network expansion parameter scaling check
m, n0, k = sp.symbols("m n0 k", positive=True, integer=True)
# Between two consecutive expanded layers, each layer has n0 + m*k nodes after m new tasks
params_two_layers = sp.expand((n0 + m * k) ** 2)
print(f"\n[2H] Network expansion parameter count between two expanded layers: {params_two_layers} (quadratic in m)")
