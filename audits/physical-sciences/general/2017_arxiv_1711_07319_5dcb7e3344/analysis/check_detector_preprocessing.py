# Standalone check of Table 8 input-size rows (hardcoded from the paper).
# Table 8 rows: (model, height x width, FLOPs in G, AP(OKS))
rows = [
    ("8-stage Hourglass", (256, 192), 19.5, 66.9),
    ("8-stage Hourglass", (256, 256), 25.9, 67.1),
    ("CPN* (ResNet-50)", (256, 192), 6.2, 68.6),
    ("CPN (ResNet-50)", (256, 192), 6.2, 69.4),
    ("CPN* (ResNet-50)", (384, 288), 13.9, 70.6),
    ("CPN (ResNet-50)", (384, 288), 13.9, 71.6),
]

hourglass_256x192 = [r for r in rows if r[0] == "8-stage Hourglass" and r[1] == (256, 192)][0]
hourglass_256x256 = [r for r in rows if r[0] == "8-stage Hourglass" and r[1] == (256, 256)][0]
diff = hourglass_256x256[2] - hourglass_256x192[2]
cpn_sizes = sorted({r[1] for r in rows if r[0] == "CPN (ResNet-50)"})

print(f"Hourglass 256x192 FLOPs: {hourglass_256x192[2]:.1f}G, AP(OKS) {hourglass_256x192[3]:.1f}")
print(f"Hourglass 256x256 FLOPs: {hourglass_256x256[2]:.1f}G, AP(OKS) {hourglass_256x256[3]:.1f}")
print(f"Square-input FLOPs difference: {diff:.1f}G")
print(f"Text states: almost 2G FLOPs")
print(f"Difference minus 2.0G: {diff - 2.0:.1f}G")
print(f"Table difference divided by 2.0G: {diff / 2.0:.2f}x")
print(f"CPN (ResNet-50) input sizes in Table 8: {cpn_sizes}")
print(f"AP(OKS) square minus rectangle: {hourglass_256x256[3] - hourglass_256x192[3]:.1f}")
