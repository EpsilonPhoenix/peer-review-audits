# Table 6 as printed in the paper: columns and the only four rows.
columns = ["Loss / Evaluation", "AP", "AP75"]
rows = [
    ("IoU loss", 51.0, 54.7),
    ("GIoU loss", 51.1, 55.4),
    ("DIoU loss", 51.3, 55.7),
    ("CIoU loss", 51.5, 56.4),
]
print(f"Columns printed: {columns}")
for r in rows:
    print(f"  Row: {r[0]} AP={r[1]} AP75={r[2]}")
nms_rows = [r for r in rows if "Cluster" in r[0] or "NMS" in r[0] or "W+D" in r[0]]
speed_cols = [c for c in columns if "FPS" in c or "Time" in c]
print(f"Rows naming any NMS/Cluster method: {nms_rows} (count={len(nms_rows)})")
print(f"FPS/Time columns printed: {speed_cols} (count={len(speed_cols)})")
