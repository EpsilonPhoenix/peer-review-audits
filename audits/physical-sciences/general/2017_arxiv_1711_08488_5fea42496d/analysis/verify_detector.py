# Values hardcoded from the supplement table "2D object detection AP on KITTI test set"
# Order per row: Cars Easy/Moderate/Hard, Pedestrians Easy/Moderate/Hard, Cyclists Easy/Moderate/Hard.
swc = [90.82, 90.05, 80.59, 87.06, 78.65, 73.92, 86.02, 77.58, 68.44]
rrc = [90.61, 90.22, 87.44, 84.14, 75.33, 70.39, 84.96, 76.47, 65.46]
ours = [90.78, 90.00, 80.80, 87.81, 77.25, 74.46, 84.90, 72.25, 65.14]
labels = ["Cars Easy", "Cars Moderate", "Cars Hard", "Pedestrians Easy", "Pedestrians Moderate", "Pedestrians Hard", "Cyclists Easy", "Cyclists Moderate", "Cyclists Hard"]
print("SWC mean AP =", round(sum(swc) / 9, 2))
print("RRC mean AP =", round(sum(rrc) / 9, 2))
print("Ours mean AP =", round(sum(ours) / 9, 2))
best_wins = sum(1 for o, s, r in zip(ours, swc, rrc) if o > max(s, r))
print("cells where Ours beats both competitors =", best_wins, "of 9")
print("cells where Ours beats SWC =", sum(1 for o, s in zip(ours, swc) if o > s), "of 9")
print("cells where Ours beats RRC =", sum(1 for o, r in zip(ours, rrc) if o > r), "of 9")
gaps = [(labels[i], round(ours[i] - max(swc[i], rrc[i]), 2)) for i in range(9)]
print("Ours minus best competitor by cell =", gaps)
print("largest deficit =", min(gaps, key=lambda x: x[1]))
