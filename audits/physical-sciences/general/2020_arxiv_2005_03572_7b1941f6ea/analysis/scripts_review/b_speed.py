# Standalone reciprocal check: FPS should equal 1000 / time_ms.
# Rows copied directly from the paper's YOLO v3 NMS comparison table.
rows = [
    ("Fast NMS", 71.9, 13.9),
    ("Original NMS", 9.6, 103.9),
    ("Original NMS (TorchVision)", 69.0, 14.5),
    ("Weighted-NMS", 6.2, 162.3),
    ("Cluster-NMS", 65.4, 15.3),
    ("Cluster-NMS_D", 60.6, 16.5),
    ("Cluster-NMS_W", 57.1, 15.8),
    ("Cluster-NMS_W+D", 53.5, 17.1),
]
for name, fps, t in rows:
    implied = 1000.0/t
    print(f"{name:28s} FPS={fps:5.1f} time={t:6.1f}ms  1000/time={implied:6.2f}  diff={fps-implied:+.2f}")
print()
for name, fps, t in rows[-2:]:
    lo = 1000.0/(t+0.05); hi = 1000.0/(t-0.05)
    print(f"{name}: time {t}ms (rounded to 0.1) implies FPS in [{lo:.2f}, {hi:.2f}], not {fps}")
print()
print("Claimed Cluster-NMS_W speedup over Weighted-NMS: 6.1x")
print("FPS ratio 57.1/6.2 =", round(57.1/6.2,2))
print("Time ratio 162.3/15.8 =", round(162.3/15.8,2))
