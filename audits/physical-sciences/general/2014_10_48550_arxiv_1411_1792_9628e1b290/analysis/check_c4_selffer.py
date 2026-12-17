# Standalone check for Figure 3 final-layer drops and the missing same-task control.
# Drops are base accuracy minus frozen-transfer accuracy (positive = worse than base),
# read from Figure 3: top-left per-direction markers and bottom-panel means.
dissim_drops = [0.000, -0.003, 0.009, 0.032, 0.073, 0.130, 0.166, 0.250]  # mean of the two man-made/natural directions
sim_drops = [0.000, -0.003, 0.001, 0.006, 0.025, 0.047, 0.045, 0.083]     # mean AnB, random splits
nat_final_drop = 0.254   # natural target (449 classes), Figure 3 top-left upper line
man_final_drop = 0.246   # man-made target (551 classes), Figure 3 top-left lower line
print(f"per-direction final drops: natural {nat_final_drop:.3f}, man-made {man_final_drop:.3f}")
print(f"their mean = {(nat_final_drop + man_final_drop) / 2:.3f} (text: 25%)")
for n in range(8):
    print(f"n={n}: dissimilar drop {dissim_drops[n]:.3f}, similar drop {sim_drops[n]:.3f}, difference {dissim_drops[n] - sim_drops[n]:.3f}")
print(f"final-layer difference = {dissim_drops[7] - sim_drops[7]:.3f}")
print("Break-even: an unmeasured man-made/natural selffer (same-task) drop exceeding the similar-task")
print("selffer drop by the difference above, at each n, would explain the whole dissimilar/similar gap at that n.")
print("At n=7 that break-even excess is 0.167, even though the text says the similar-task selffer is")
print("nearly back to base level by layer 7; no selffer curve is reported for the man-made/natural bases.")
