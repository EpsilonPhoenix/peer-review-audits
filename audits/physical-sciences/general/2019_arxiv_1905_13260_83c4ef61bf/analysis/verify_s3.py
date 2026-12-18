# Degradation values quoted in the Comparison between Different Scales section.
data = {"BiC": (10.5, 16.0), "EEIL": (15.1, 37.2), "iCaRL": (31.1, 45.2)}
for name, (d100, d1000) in data.items():
    print(f"{name}: absolute increase = {d1000-d100:.1f} points, relative increase = {(d1000-d100)/d100*100:.1f}%")
print(f"Implied ImageNet-1000 upper bound from BiC: {73.2+16.0:.1f}")
print(f"Implied ImageNet-1000 upper bound from EEIL: {52.0+37.2:.1f}")
print(f"Implied ImageNet-1000 upper bound from iCaRL: {44.0+45.2:.1f}")
print("No ImageNet-100 final accuracies or upper bound are tabulated, so the 100-class degradations cannot be recomputed from Tables 1-2.")
