# Comparator rows hard-coded from Table 1 in the paper.
lwf = [90.0, 77.0, 68.0, 59.5, 52.5, 49.5, 46.5, 43.0, 40.5, 39.0]
icarl = [90.0, 83.0, 77.5, 70.5, 63.0, 57.5, 53.5, 50.0, 48.0, 44.0]
eeil = [95.0, 95.5, 86.0, 77.5, 71.0, 68.0, 62.0, 59.8, 55.0, 52.0]
bic = [94.1, 92.5, 89.6, 89.1, 85.7, 83.2, 80.2, 77.5, 75.0, 73.2]
def count_half(v):
    return sum(1 for x in v if abs(x*2-round(x*2)) < 1e-9)
for name, v in [("LwF", lwf), ("iCaRL", icarl), ("EEIL", eeil), ("BiC", bic)]:
    print(f"{name}: {count_half(v)}/10 values are exact multiples of 0.5")
print(f"Estimated rivals combined: {count_half(lwf)+count_half(icarl)+count_half(eeil)}/30 values are exact multiples of 0.5")
print("Rounding to the nearest 0.5 leaves up to 0.25 points of uncertainty per reading, yet gains are quoted to 0.1 points.")
