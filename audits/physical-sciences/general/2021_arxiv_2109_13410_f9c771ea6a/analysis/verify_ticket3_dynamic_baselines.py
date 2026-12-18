# Standalone verification: dynamic-object comparison coverage.
# From the paper's label-transfer baseline table (static and dynamic columns;
# "--" = not evaluated) and the per-class dynamic table. Numbers hardcoded
# from the paper. No file reads.
# method: (label source, static mIoU, static Acc, dynamic mIoU or None, dynamic Acc or None)
rows = [
    ("Label Prop.", "2D", 49.0, 81.0, 37.2, 59.1),
    ("Sparse Track. + GC", "2D", 51.2, 79.1, 8.2, 12.5),
    ("3D Prop. + GC", "2D", 72.1, 87.4, 14.5, 21.7),
    ("Fully Conn. CRF", "2D", 63.6, 88.7, None, None),
    ("PSPNet", "CS + 3D", 67.2, 90.4, None, None),
    ("3D Primitives + GC", "3D", 49.4, 73.4, None, None),
    ("3D Mesh + GC", "3D", 66.8, 85.7, None, None),
    ("3D Points + GC", "3D", 72.6, 87.8, None, None),
    ("Proposed Method", "3D", 81.2, 93.1, 63.5, 94.1),
]
missing_3d = [r[0] for r in rows if r[1] == "3D" and r[4] is None and r[0] != "Proposed Method"]
evaluated_dynamic = [(r[0], r[4]) for r in rows if r[4] is not None and r[0] != "Proposed Method"]
best_dynamic_baseline = max(evaluated_dynamic, key=lambda x: x[1])
static_3d = [(r[0], r[2]) for r in rows if r[1] == "3D" and r[0] != "Proposed Method"]
best_static_3d = max(static_3d, key=lambda x: x[1])
print(f"3D-to-2D baselines with NO dynamic result: {missing_3d}")
print(f"Best EVALUATED dynamic baseline: {best_dynamic_baseline[0]} mIoU {best_dynamic_baseline[1]}")
print(f"Proposed Method dynamic mIoU: 63.5")
print(f"Best 3D-to-2D baseline on STATIC (no dynamic result reported): {best_static_3d[0]} mIoU {best_static_3d[1]}")
print("Dynamic superiority is therefore demonstrated only against the evaluated 2D-transfer baselines,")
print("not against the 3D-to-2D baselines that are the strongest static competitors.")
print(f"MISSING DYNAMIC 3D BASELINES: {len(missing_3d)} of {len(static_3d)}")
