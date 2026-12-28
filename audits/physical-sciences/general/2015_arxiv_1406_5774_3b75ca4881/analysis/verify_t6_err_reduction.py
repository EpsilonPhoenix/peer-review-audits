# Audit of Table 6 relative error reduction: (opt - std) / (100 - std) * 100
rows = [
    ("VOC07", 71.8, 80.7, 32), ("MIT", 64.9, 71.3, 18), ("SUN", 49.6, 56.0, 13),
    ("SunAtt", 91.4, 92.5, 13), ("UIUC", 90.6, 91.5, 10), ("H3D", 73.8, 74.6, 4),
    ("Pet", 78.5, 88.1, 45), ("CUB", 62.8, 67.1, 12), ("Flower", 90.5, 91.3, 8),
    ("VOCa.", 69.2, 74.3, 17), ("Act40", 58.9, 66.4, 18), ("Phrase", 77.3, 82.3, 22),
    ("Holid.", 86.2, 90.0, 28), ("UKB", 93.0, 96.3, 47), ("Oxf.", 73.0, 79.0, 22),
    ("Paris", 81.3, 85.1, 20), ("Scul.", 53.7, 67.9, 31),
]
for name, std, opt, rep in rows:
    calc = (opt - std) / (100.0 - std) * 100.0
    if abs(calc - rep) >= 0.6:
        print(f"ROUNDING MISMATCH {name}: ({opt}-{std})/(100-{std}) = {calc:.2f}% (rounds to {round(calc)}%, reported {rep}%)")
print(f"Max reported Err. Reduction = {max(r for _,_,_,r in rows)}% (UKB)")
