# Values transcribed from the paper's appendix sweep tables for
# CLIP ViT-L/14@336px and CLIP ViT-B/16 (the alpha=0.00 rows), plus the
# main-results Table 1 zero-shot (PyTorch) row.
# Columns: ImageNet, IN-V2, IN-R, IN-Sketch, ObjectNet, IN-A,
#          Avg shifts, Avg ref.+shifts
cols = ["ImageNet", "IN-V2", "IN-R", "IN-Sketch", "ObjectNet", "IN-A", "Avg shifts", "Avg ref.+shifts"]
vit_l_e2e_alpha0 = [76.6, 70.5, 89.0, 60.9, 68.5, 77.6, 73.3, 74.9]
vit_l_lc_alpha0 = [76.6, 70.5, 89.0, 60.9, 69.1, 77.7, 73.4, 75.0]
vit_b_e2e_alpha0 = [68.3, 61.9, 77.6, 48.2, 53.0, 49.8, 58.1, 63.2]
vit_b_lc_alpha0 = [68.4, 62.6, 77.6, 48.2, 53.8, 50.0, 58.4, 63.4]
for label, e2e, lc in [
    ("ViT-L/14@336px", vit_l_e2e_alpha0, vit_l_lc_alpha0),
    ("ViT-B/16", vit_b_e2e_alpha0, vit_b_lc_alpha0),
]:
    diffs = [round(l - e, 1) for l, e in zip(lc, e2e)]
    print(label, "linear-classifier alpha=0 minus end-to-end alpha=0:", dict(zip(cols, diffs)))
    print(label, "number of differing columns:", sum(1 for d in diffs if d != 0.0),
          "largest absolute difference:", max(abs(d) for d in diffs))
print("Main Table 1 zero-shot (PyTorch) row equals ViT-L linear-classifier alpha=0 row:",
      vit_l_lc_alpha0 == [76.6, 70.5, 89.0, 60.9, 69.1, 77.7, 73.4, 75.0])
