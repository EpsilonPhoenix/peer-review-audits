# Table 1 (retrained YOLACT), Table 2 (released YOLACT), Table 3 (BlendMask-RT)
# Rows hardcoded as (label, AP, AR100) from the paper tables on MS COCO 2017 validation.
rows = [
    ("T1 Smooth-l1 Fast", 29.1, 40.3),
    ("T1 CIoU Fast", 29.6, 40.3),
    ("T1 CIoU Original", 29.7, 41.7),
    ("T1 CIoU Cluster", 29.7, 41.7),
    ("T1 CIoU Cluster-S", 30.3, 43.6),
    ("T1 CIoU Cluster-S+D", 30.2, 43.8),
    ("T2 released Fast", 29.8, 40.8),
    ("T2 released Original", 29.9, 42.1),
    ("T2 released Cluster", 29.9, 42.1),
    ("T2 released Cluster-S", 30.5, 44.1),
    ("T2 released Cluster-S+D", 30.4, 44.3),
    ("T3 GIoU Fast", 34.4, 46.8),
    ("T3 CIoU Fast", 34.9, 47.0),
    ("T3 CIoU TorchOriginal", 35.1, 48.5),
    ("T3 CIoU Cluster", 35.1, 48.5),
    ("T3 CIoU Cluster-W", 35.2, 48.7),
    ("T3 CIoU Cluster-W+D", 35.2, 48.8),
]
# Segmentation gain claimed in abstract: +1.1 AP, +3.5 AR100
seg_ap = round(30.2 - 29.1, 1)
seg_ar = round(43.8 - 40.3, 1)
print(f"Segmentation pair T1 Smooth Fast -> T1 CIoU S+D: AP diff = {seg_ap:.1f}, AR100 diff = {seg_ar:.1f}")
print("Abstract claim: segmentation +1.1 AP / +3.5 AR100 ; detection +1.7 AP / +6.2 AR100")
matches = []
for name_a, ap_a, ar_a in rows:
    for name_b, ap_b, ar_b in rows:
        if round(ap_b - ap_a, 1) == 1.7 and round(ar_b - ar_a, 1) == 6.2:
            matches.append((name_a, name_b))
print(f"Ordered row pairs (of {len(rows)} rows) matching detection +1.7 AP and +6.2 AR100: {matches}")
print(f"Number of matching pairs: {len(matches)}")
