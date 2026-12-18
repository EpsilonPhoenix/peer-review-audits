# Values printed in the paper's SSD table (AP, AP75) and Faster R-CNN table (AP, AP75, AP small).
ssd = {"IoU loss": (51.0, 54.7), "GIoU loss": (51.1, 55.4), "DIoU loss": (51.3, 55.7), "CIoU loss": (51.5, 56.4)}
faster = {"IoU loss": (37.9, 40.8, 21.6), "GIoU loss": (38.0, 41.1, 21.5), "DIoU loss": (38.1, 41.1, 21.7), "CIoU loss": (38.7, 42.0, 21.3)}
print("SSD CIoU minus each rival (AP points):", {k: round(51.5 - v[0], 1) for k, v in ssd.items() if k != "CIoU loss"})
print("SSD adjacent AP gaps: IoU->GIoU", round(51.1-51.0, 1), "GIoU->DIoU", round(51.3-51.1, 1), "DIoU->CIoU", round(51.5-51.3, 1))
print("Faster R-CNN CIoU minus DIoU: AP", round(38.7-38.1, 1), "AP75", round(42.0-41.1, 1), "AP small", round(21.3-21.7, 1))
print("Faster R-CNN small-object AP by loss:", {k: v[2] for k, v in faster.items()})
print("CIoU small-object AP is the lowest:", 21.3 == min(v[2] for v in faster.values()))
