# Standalone check using per-class IoU values printed in the paper's
# 2D semantic segmentation per-class table (FCN and PSPNet rows).
# Class order: Road, Sdwlk, Bldg, Wall, Fence, Pole, Trlgt, Trsgn,
# Vegt, Terr, Sky, Persn, Rider, Car, Truck, Motor, Bicyc.
classes = ["Road", "Sdwlk", "Bldg", "Wall", "Fence", "Pole", "Trlgt",
           "Trsgn", "Vegt", "Terr", "Sky", "Persn", "Rider", "Car",
           "Truck", "Motor", "Bicyc"]
fcn = [95.6, 84.5, 84.1, 43.4, 38.6, 31.1, 0.0, 38.0, 90.6, 85.7,
       91.2, 40.5, 29.3, 94.6, 42.4, 28.4, 0.0]
pspnet = [96.6, 87.3, 87.0, 65.0, 55.6, 40.1, 0.0, 43.0, 92.6, 88.4,
          91.9, 55.5, 48.3, 95.6, 60.4, 52.1, 44.1]

# 2D evaluation omits Train and Bus from 19 classes, leaving these 17.
mean17_fcn = sum(fcn) / len(fcn)
mean17_pspnet = sum(pspnet) / len(pspnet)

# 3D evaluation additionally discards Sky and ignores Rider,
# leaving 19 - 4 = 15 classes. Recompute the 2D means on that
# common 15-class set (drop Sky and Rider) for a like-for-like set.
keep = [i for i, c in enumerate(classes) if c not in ("Sky", "Rider")]
mean15_fcn = sum(fcn[i] for i in keep) / len(keep)
mean15_pspnet = sum(pspnet[i] for i in keep) / len(keep)

print(f"2D classes in per-class table: {len(classes)}")
print(f"3D classes after omitting Train, Bus, Sky, Rider from 19: {19 - 4}")
print(f"FCN 17-class mean: {mean17_fcn:.4f} (reported 54.0)")
print(f"PSPNet 17-class mean: {mean17_pspnet:.4f} (reported 64.9)")
print(f"FCN common-15 mean (excluding Sky, Rider): {mean15_fcn:.4f}")
print(f"PSPNet common-15 mean (excluding Sky, Rider): {mean15_pspnet:.4f}")
print(f"FCN drop from 17-class to common-15 mean: {mean17_fcn - mean15_fcn:.4f}")
print(f"PSPNet drop from 17-class to common-15 mean: {mean17_pspnet - mean15_pspnet:.4f}")
