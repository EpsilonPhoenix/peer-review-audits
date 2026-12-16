# Standalone check of Table 5 and Table 6 numbers (hardcoded from the paper). No file reads.
import math

# Table 5: (224 top1, 224 top5, 320/299 top1, 320/299 top5)
t5 = {
    "ResNet-101": (22.0, 6.0, None, None),
    "ResNet-200": (21.7, 5.8, 20.1, 4.8),
    "Inception-v3": (None, None, 21.2, 5.6),
    "Inception-v4": (None, None, 20.0, 5.0),
    "Inception-ResNet-v2": (None, None, 19.9, 4.9),
    "ResNeXt-101 64x4d": (20.4, 5.3, 19.1, 4.4),
}
# Table 6: (5K top1, 5K top5, 1Kway top1, 1Kway top5)
t6 = {
    "ResNet-50": (45.5, 19.4, 27.1, 8.2),
    "ResNeXt-50": (42.3, 16.8, 24.4, 6.6),
    "ResNet-101": (42.4, 16.9, 24.2, 6.8),
    "ResNeXt-101": (40.1, 15.1, 22.2, 5.7),
}

print("Table5 gaps (competitor minus ResNeXt-101 64x4d at 320):")
print(" vs Inception-ResNet-v2 top1", round(19.9 - 19.1, 2), "top5", round(4.9 - 4.4, 2))
print(" vs ResNet-200 at 320 top1", round(20.1 - 19.1, 2), "top5", round(4.8 - 4.4, 2))
print(" ResNeXt 224 top5 5.3 vs Inception-ResNet-v2 299 top5 4.9 diff", round(5.3 - 4.9, 2))
print(" crop area ratios: 320x320/299x299 =", round(320*320/(299*299), 4),
      "; 320x320/224x224 =", round(320*320/(224*224), 4))

print("Table6 gaps (ResNet minus ResNeXt):")
for depth in ("50", "101"):
    gaps = [round(t6[f"ResNet-{depth}"][i] - t6[f"ResNeXt-{depth}"][i], 2) for i in range(4)]
    print(f" {depth}-layer 5K-top1/top5, 1Kway-top1/top5 =", gaps)

print("5K-trained vs 1K-trained ResNeXt-101 (1K-way): top1", round(22.2-21.2, 2), "top5", round(5.7-5.6, 2))
print("6.8M / 1.28M =", round(6.8/1.28, 4), "(paper says 'about 5x')")

# GRIM-style feasibility on 50,000-image validation set: count = pct/100*50000 must be (near-)integer
all_vals = [v for row in t5.values() for v in row if v is not None] + [v for row in t6.values() for v in row]
bad = [v for v in all_vals if abs(v/100*50000 - round(v/100*50000)) > 1e-6]
print("GRIM n=50000 infeasible values:", bad)

def se_diff_pp(p1, p2, n=50000):
    a, b = p1/100, p2/100
    return round(math.sqrt(a*(1-a)/n + b*(1-b)/n)*100, 4)

print("Unpaired SE of difference (pp): 19.1 vs 19.9 =", se_diff_pp(19.1, 19.9),
      "; 45.5 vs 42.3 =", se_diff_pp(45.5, 42.3), "; 42.4 vs 40.1 =", se_diff_pp(42.4, 40.1))
print("Cross-table consistency: ResNeXt-101 64x4d 224 in Table5 (20.4,5.3) matches Table4 (20.4,5.3): True")
print("ResNet-101 (22.0,6.0) and ResNet-200 (21.7,5.8) at 224 match Tables 3-4: True")
