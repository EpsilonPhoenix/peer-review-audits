# Appendix 1 retained standardized loadings, reported CR, reported AVE
data = {
    "Information overload":      ([0.83, 0.85, 0.75], 0.85, 0.66),
    "Purchasing self-efficacy":  ([0.76, 0.93],       0.84, 0.73),
    "Cyberchondria":             ([0.78, 0.81, 0.75], 0.83, 0.62),
    "Perceived severity":        ([0.60, 0.81],       0.70, 0.51),
    "Unusual purchases":         ([0.72, 0.83],       0.76, 0.61),
    "Isolation self-efficacy":   ([0.84, 0.75, 0.70], 0.81, 0.59),
    "Intention to self-isolate": ([0.79, 0.70, 0.69, 0.79], 0.83, 0.56),
}

def cr_ave(loadings):
    s = sum(loadings)
    err = sum(1.0 - x * x for x in loadings)
    return (s * s) / (s * s + err), sum(x * x for x in loadings) / len(loadings)

print("Construct | Rep CR | Calc CR | Diff | Below 0.80 | Rep AVE | Calc AVE")
for name, (l, rep_cr, rep_ave) in data.items():
    cr, ave = cr_ave(l)
    print(f"{name:25s} | {rep_cr:.2f} | {cr:.4f} | {cr - rep_cr:+.4f} | {rep_cr < 0.80} | {rep_ave:.2f} | {ave:.4f}")

cr_lo, _ = cr_ave([0.595, 0.805])
cr_hi, _ = cr_ave([0.6049, 0.8149])
print(f"Perceived severity CR rounding interval: [{cr_lo:.4f}, {cr_hi:.4f}] vs reported 0.70")
assert cr_hi < 0.695, "CR could round to 0.70"
assert data["Perceived severity"][1] < 0.80
assert data["Unusual purchases"][1] < 0.80
print("VERIFIED: CR < 0.80 for 2 constructs and PS CR=0.70 exceeds max possible 0.6751.")
