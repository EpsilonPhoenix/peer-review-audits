# SSD results rows exactly as printed in the paper's SSD table (PASCAL VOC 2007):
# loss name, AP, AP75. The caption/text promise loss AND suppression-method results.
rows = [
    ("IoU loss", 51.0, 54.7),
    ("GIoU loss", 51.1, 55.4),
    ("DIoU loss", 51.3, 55.7),
    ("CIoU loss", 51.5, 56.4),
]
suppression_rows = [r for r in rows if "suppression" in r[0].lower() or "nms" in r[0].lower() or "cluster" in r[0].lower()]
print(f"SSD table rows printed: {len(rows)}")
print(f"rows naming a suppression/NMS method: {len(suppression_rows)}")
for name, ap, ap75 in rows:
    print(f"{name}: AP={ap:.1f} AP75={ap75:.1f}")
print(f"CIoU minus DIoU AP = {51.5-51.3:.1f} points")
