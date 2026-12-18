# Ticket 1 verification: fixed alpha=0.5 vs standard fine-tuning for non-CLIP models.
# Numbers hardcoded from the across-models summary table (FINETUNED and WiSE-FT alpha=0.5 rows)
# and from the alpha-sweep tables for ALIGN (alpha=0.65), JFT (alpha=0.80), BASIC-M (alpha=0.75),
# BASIC-L (alpha=0.20), as printed in the paper. Each tuple is (ImageNet, Avg shifts, Avg ref+shifts).
finetuned = {
    "ALIGN":    (88.2, 75.0, 81.6),
    "JFT ViT-H": (85.4, 69.8, 77.6),
    "BASIC-M":  (86.2, 73.2, 79.7),
    "BASIC-L":  (87.5, 76.3, 81.9),
}
wise05 = {
    "ALIGN":    (86.3, 78.4, 82.3),
    "JFT ViT-H": (82.9, 72.1, 77.5),
    "BASIC-M":  (85.6, 77.3, 81.4),
    "BASIC-L":  (87.9, 83.4, 85.7),
}
# Zero-shot BASIC-L average on the five shifts (summary table), for comparison.
basicl_zeroshot_shifts = 84.1
# Single-alpha rows from the sweeps that recover ImageNet (ALIGN, JFT, BASIC-M)
# or raise BASIC-L shifts above the zero-shot value (BASIC-L at alpha=0.20).
tuned = {
    "ALIGN alpha=0.65":     (87.5, 78.0, 82.8),
    "JFT alpha=0.80":       (85.2, 72.0, 78.6),
    "BASIC-M alpha=0.75":   (86.2, 76.1, 81.2),
    "BASIC-L alpha=0.20":   (87.5, 85.0, 86.2),
}
print("Fixed alpha=0.5 minus standard fine-tuning (ImageNet, Avg shifts, Avg ref+shifts):")
for name in finetuned:
    d = tuple(round(w - f, 1) for w, f in zip(wise05[name], finetuned[name]))
    print(f"  {name}: ImageNet {d[0]:+.1f}, shifts {d[1]:+.1f}, combined {d[2]:+.1f}")
print(f"BASIC-L alpha=0.5 shifts minus zero-shot shifts: {wise05['BASIC-L'][1] - basicl_zeroshot_shifts:+.1f}")
print("Tuned single-alpha rows minus fine-tuning (or minus zero-shot for BASIC-L shifts):")
tuned_base = {"ALIGN alpha=0.65": "ALIGN", "JFT alpha=0.80": "JFT ViT-H", "BASIC-M alpha=0.75": "BASIC-M", "BASIC-L alpha=0.20": "BASIC-L"}
for name, v in tuned.items():
    base = finetuned[tuned_base[name]]
    print(f"  {name}: ImageNet {v[0]-base[0]:+.1f}, shifts {v[1]-base[1]:+.1f}, combined {v[2]-base[2]:+.1f}")
print(f"BASIC-L alpha=0.20 shifts minus zero-shot shifts: {tuned['BASIC-L alpha=0.20'][1] - basicl_zeroshot_shifts:+.1f}")
