# Numbers hardcoded from the Caltech101 and Pascal VOC 2007 classification
# tables in the paper. Each pair is (no-SPP column (a), SPP column (b)).
caltech = {
    "conv4": (80.12, 81.03),
    "conv5": (84.40, 83.76),
    "pool 6x6": (87.98, 87.60),
    "fc6/8": (87.86, 88.54),
    "fc7/9": (85.30, 86.10),
}
voc = {
    "conv4": (59.96, 57.28),
    "conv5": (66.34, 65.43),
    "pool 6x6": (69.14, 68.76),
    "fc6/8": (74.86, 75.55),
    "fc7/9": (75.90, 76.45),
}
for name, table in [("Caltech101", caltech), ("VOC 2007", voc)]:
    negatives = []
    for layer, (a, b) in table.items():
        diff = round(b - a, 2)
        print(f"{name} {layer}: SPP minus no-SPP = {diff:+.2f}")
        if diff < 0:
            negatives.append(layer)
    print(f"{name}: {len(negatives)} of {len(table)} comparable layers decrease: {negatives}")
print("The fully-connected layers improve, but SPP is not better at every layer.")
