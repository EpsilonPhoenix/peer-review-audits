# Numbers hardcoded from the Pascal VOC 2007 classification table in the paper.
# Column (d): SPP ZF-5, full image, shorter side 392, fc7/9 mAP 80.10.
# Column (e): SPP Overfeat-7, full image, shorter side 364, fc7/9 mAP 82.44.
d_size = 392
e_size = 364
d_map = 80.10
e_map = 82.44
print(f"(d) SPP ZF-5 at size {d_size}: {d_map:.2f} mAP")
print(f"(e) SPP Overfeat-7 at size {e_size}: {e_map:.2f} mAP")
print(f"mAP change (e)-(d) = {e_map - d_map:.2f} points")
print(f"size change (e)-(d) = {e_size - d_size} pixels (392 -> 364)")
print("Architecture and input scale both change between (d) and (e).")
print("So the (e)-(d) gain does not isolate the effect of architecture alone.")
