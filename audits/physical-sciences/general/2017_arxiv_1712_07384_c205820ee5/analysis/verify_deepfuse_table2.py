import numpy as np

# (Mertens09, Li13, DF-Baseline, DF-UnSupervised) from Table 2
rows = {
    "AgiaGalini": (0.9721, 0.9409, 0.9477, 0.9813),
    "Balloons": (0.9601, 0.9366, 0.9717, 0.9766),
    "Belgium house": (0.9655, 0.9673, 0.9677, 0.9727),
    "Building": (0.9801, 0.9685, 0.965, 0.9826),
    "Cadik lamp": (0.9658, 0.9434, 0.9683, 0.9638),
    "Candle": (0.9681, 0.9017, 0.9704, 0.9893),
    "Chinese garden": (0.990, 0.9887, 0.9673, 0.9838),
    "Corridor": (0.9616, 0.9708, 0.9740, 0.9740),
    "Garden": (0.9715, 0.932, 0.9385, 0.9872),
    "Hostel": (0.9678, 0.9742, 0.9715, 0.985),
    "House": (0.9748, 0.9556, 0.9601, 0.9607),
    "Kluki Bartlomiej": (0.9811, 0.9645, 0.9723, 0.9742),
    "Landscape": (0.9778, 0.943, 0.9522, 0.9913),
    "Lighthouse": (0.9783, 0.9545, 0.9728, 0.9875),
    "Madison capitol": (0.9731, 0.9668, 0.9459, 0.9749),
    "Memorial": (0.9676, 0.9771, 0.9727, 0.9715),
    "Office": (0.9749, 0.9495, 0.9277, 0.9749),
    "Room": (0.9645, 0.9775, 0.9767, 0.9724),
    "SwissSunset": (0.9623, 0.9137, 0.9736, 0.9753),
    "Table": (0.9803, 0.9501, 0.9468, 0.9853),
    "TestChart1": (0.9769, 0.942, 0.9802, 0.9831),
    "Tower": (0.9786, 0.9779, 0.9734, 0.9738),
    "Venice": (0.9833, 0.9608, 0.9562, 0.9787),
}
exceeds = [(k, m, l, b) for k, (m, l, b, u) in rows.items() if b > max(m, l)]
print(f"DF-Baseline > max(Mertens09, Li13) in {len(exceeds)}/{len(rows)} sequences:")
for k, m, l, b in exceeds:
    print(f"  {k}: M09={m}, Li13={l}, DF-B={b} (+{b - max(m, l):.4f})")
print(f"Mean DF-Baseline={np.mean([v[2] for v in rows.values()]):.4f}, M09={np.mean([v[0] for v in rows.values()]):.4f}, Li13={np.mean([v[1] for v in rows.values()]):.4f}")
print(f"Mean DF-UnSupervised={np.mean([v[3] for v in rows.values()]):.4f} (Table 1 Addition=0.9782)")
