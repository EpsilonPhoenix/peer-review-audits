# Standalone check of the ImageNet-100 -> ImageNet-1000 scaling yardstick.
# All numbers hard-coded from the paper text and Table 1 (no file reads).
# Quoted shortfalls vs the all-data upper bound, Comparison between Different Scales:
degradation = {"BiC": (10.5, 16.0), "EEIL": (15.1, 37.2), "iCaRL": (31.1, 45.2)}
# Table 1 final (1000-class) accuracies:
final_1000 = {"BiC": 73.2, "EEIL": 52.0, "iCaRL": 44.0}
for name, (d100, d1000) in degradation.items():
    print(f"{name}: level {d100:.1f} -> {d1000:.1f}; absolute growth = {d1000-d100:.1f} points; "
          f"relative growth = {(d1000-d100)/d100*100:.1f}%; ratio = {d1000/d100:.2f}")
for name, final in final_1000.items():
    print(f"Implied ImageNet-1000 upper bound from {name}: {final + degradation[name][1]:.1f}")
print("Absolute-points ordering of growth: BiC (5.5) < iCaRL (14.1) < EEIL (22.1).")
print("Relative ordering of growth: iCaRL (+45.3%, ratio 1.45) < BiC (+52.4%, ratio 1.52) < EEIL (+146.4%).")
print("Level ordering at both scales puts iCaRL last, but growth-relative ordering puts iCaRL ahead of BiC.")
print("No ImageNet-100 final accuracies or upper bound are tabulated; the 100-class levels cannot be audited from Tables 1-2.")
