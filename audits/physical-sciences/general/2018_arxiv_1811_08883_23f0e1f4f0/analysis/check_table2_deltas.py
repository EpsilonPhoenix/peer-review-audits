# Verify Table 2 deltas (random init minus w/ pre-train)
# Source: Table 2 (parsed/tables/table_2.json / paper.md)
rows = {
    # model: (random_init, pretrain, reported_delta)
    "R50 AP_bbox":    (41.3, 41.1, +0.2),
    "R50 AP_bbox_50": (61.8, 61.7, +0.1),
    "R50 AP_bbox_75": (45.6, 44.6, +1.0),
    "R50 AP_mask":    (36.6, 36.4, +0.2),
    "R50 AP_mask_50": (59.0, 58.5, +0.5),
    "R50 AP_mask_75": (38.9, 38.7, +0.2),
    "R101 AP_bbox":    (42.7, 42.3, +0.4),
    "R101 AP_bbox_50": (62.9, 62.6, +0.3),
    "R101 AP_bbox_75": (47.0, 46.2, +0.8),
    "R101 AP_mask":    (37.6, 37.2, +0.4),
    "R101 AP_mask_50": (59.9, 59.7, +0.2),
    "R101 AP_mask_75": (39.7, 39.7,  0.0),
}
ok = True
for name, (ri, pt, reported) in rows.items():
    calc = round(ri - pt, 1)
    match = calc == reported
    ok = ok and match
    print(f"{name}: {ri}-{pt}={calc:+.1f} reported={reported:+.1f} {'OK' if match else 'MISMATCH'}")
print("ALL OK" if ok else "MISMATCH FOUND")
