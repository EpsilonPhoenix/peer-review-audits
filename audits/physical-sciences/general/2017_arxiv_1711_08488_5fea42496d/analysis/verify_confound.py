# Standalone check: Table comparing 2D and 3D approaches (KITTI val cars, IoU 0.7).
# Accuracy values hardcoded from that table. Factors that also change between
# rows, as stated in the paper text, are listed after the arithmetic:
# - ConvNet rows: VGG models on RGB-D image patches.
# - 2D mask: FCN trained from the COCO dataset (paper's words).
# - 3D mask: PointNet on frustum point cloud, whose training labels are
#   KITTI points inside the ground-truth 3D box (paper's words).
# So the gaps below mix mask type with architecture, input representation,
# and mask-model training data/supervision.
acc = {
    "ConvNet no mask": 18.3,
    "ConvNet 2D mask": 27.4,
    "PointNet no mask": 33.5,
    "PointNet 2D mask": 61.6,
    "PointNet 3D mask": 74.3,
    "PointNet 2D+3D mask": 70.0,
}
print(f"PointNet 3D mask minus PointNet 2D mask: {acc['PointNet 3D mask'] - acc['PointNet 2D mask']:.1f} pp")
print(f"PointNet no mask minus ConvNet no mask (architecture+representation change, same 'no mask' label): {acc['PointNet no mask'] - acc['ConvNet no mask']:.1f} pp")
print(f"ConvNet 2D mask minus ConvNet no mask: {acc['ConvNet 2D mask'] - acc['ConvNet no mask']:.1f} pp")
print("Mask-type comparison is confounded by: architecture (VGG vs PointNet), input (RGB-D image vs point cloud), and 2D-mask FCN trained on COCO vs 3D-mask PointNet trained with KITTI ground-truth-box labels.")
