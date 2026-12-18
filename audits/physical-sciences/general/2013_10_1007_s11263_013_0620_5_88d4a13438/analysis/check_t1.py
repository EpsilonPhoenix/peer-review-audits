# Table 4 (Section 5.1.3): Single/Fast/Quality MABO, #windows.
# Single: 0.693 at 362 windows; Fast: 0.799 at 2147; Quality: 0.878 at 10108.
# Table 3 (Section 5.1.2) colour rows: HSV 0.693 at 463 boxes,
# Lab 0.690 at 328 boxes, rgI 0.693 at 362 boxes.
# Text (Section 5.1.2): first 100 HSV boxes -> MABO 0.647;
# first 328 HSV boxes -> MABO 0.690.
single_mabo, single_win = 0.693, 362
fast_mabo, fast_win = 0.799, 2147
quality_mabo, quality_win = 0.878, 10108

print(f"Fast/Single windows: {fast_win}/{single_win} = {fast_win/single_win:.3f}x, "
      f"MABO gain {fast_mabo-single_mabo:+.3f}")
print(f"Quality/Fast windows: {quality_win}/{fast_win} = {quality_win/fast_win:.3f}x, "
      f"MABO gain {quality_mabo-fast_mabo:+.3f}")
print(f"Quality/Single windows: {quality_win/single_win:.2f}x, "
      f"MABO gain {quality_mabo-single_mabo:+.3f}")

hsv_mabo, hsv_box = 0.693, 463
lab_mabo, lab_box = 0.690, 328
rgi_mabo, rgi_box = 0.693, 362
print(f"HSV vs Lab (Table 3): MABO {hsv_mabo-lab_mabo:+.3f} for "
      f"{hsv_box-lab_box:+d} boxes ({(hsv_box-lab_box)/lab_box*100:.1f}% more)")
print(f"HSV vs rgI (Table 3): MABO {hsv_mabo-rgi_mabo:+.3f} for "
      f"{hsv_box-rgi_box:+d} boxes")

# Within-strategy prefix effect quoted in Section 5.1.2 text:
# 100 -> 328 boxes of the same HSV hierarchy raises MABO 0.647 -> 0.690.
print(f"Same HSV hierarchy, 100->328 boxes: MABO {0.690-0.647:+.3f} "
      f"for {328-100:+d} boxes ({(0.690-0.647)/(328-100):.5f} per box)")

# Nested-set logic (Section 5.1.3 component lists, Table 4):
# Single colours {HSV} subset of Fast {HSV,Lab} subset of Quality
# {HSV,Lab,rgI,H,I} (likewise similarities and thresholds), so the
# box sets are nested. For any ground-truth box, best overlap over a
# superset cannot be lower than over a subset:
def best(overlaps):
    return max(overlaps)
subset_best = best([0.60])
superset_best = best([0.60, 0.65])
print(f"Nested-set check: best overlap subset={subset_best:.2f} "
      f"superset={superset_best:.2f} (superset >= subset: "
      f"{superset_best >= subset_best}); MABO is a mean of such best overlaps, "
      f"so nested enlargement alone guarantees a non-decreasing MABO")
