# Table 5 (pre-trained YOLO v3 on MS COCO 2017 validation), hardcoded from paper.
# (label, FPS, Time_ms)
speed = [
    ("Fast NMS", 71.9, 13.9),
    ("Original NMS", 9.6, 103.9),
    ("Original NMS TorchVision", 69.0, 14.5),
    ("Weighted-NMS", 6.2, 162.3),
    ("Cluster-NMS", 65.4, 15.3),
    ("Cluster-NMS D", 60.6, 16.5),
    ("Cluster-NMS W", 57.1, 15.8),
    ("Cluster-NMS W+D", 53.5, 17.1),
]
print("FPS x Time (should be about 1000 if FPS = 1000/Time):")
for label, fps, ms in speed:
    print(f"  {label}: {fps} x {ms} = {fps*ms:.1f}, implied FPS from time = {1000/ms:.2f}")
# Metrics order: AP AP50 AP75 APS APM APL AR1 AR10 AR100 ARS ARM ARL
weighted = [43.6, 63.4, 47.4, 29.0, 48.9, 53.7, 34.9, 58.1, 63.0, 47.6, 68.3, 75.5]
cluster_w = [43.6, 63.3, 47.5, 29.0, 48.9, 53.7, 34.9, 58.4, 63.8, 48.0, 69.1, 76.0]
labels = ["AP","AP50","AP75","APS","APM","APL","AR1","AR10","AR100","ARS","ARM","ARL"]
diffs = [(lab, round(b-a,1)) for lab,a,b in zip(labels, weighted, cluster_w) if round(b-a,1) != 0.0]
print(f"Weighted-NMS vs Cluster-NMS W differing metrics ({len(diffs)} of 12): {diffs}")
print(f"Speedup Cluster-W / Weighted by FPS: {57.1/6.2:.2f}x ; by Time: {162.3/15.8:.2f}x ; paper claims 6.1x")
fastest = max(speed, key=lambda r: r[1])
print(f"Highest FPS in table: {fastest[0]} at {fastest[1]} FPS (TorchVision Original is 69.0 FPS)")
