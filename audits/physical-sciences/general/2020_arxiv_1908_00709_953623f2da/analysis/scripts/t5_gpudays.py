# Numbers hardcoded from survey Table 3 (CIFAR-10):
#  AmoebaNet-B (N=6,F=128)+c/o: 97.87%, 3150 GPU days, 450 K40
#  NASNet-A (7 @ 2304)+c/o: 97.60%, 2000 GPU days, 500 P100
#  Block-QNN-Connection: 97.65%, 96 GPU days, 32 1080Ti
#  Lemonade: 97.60%, 56 GPU days, 8 Titan
#  NAO+random+c/o: 97.52%, 200 GPU days, 200 V100
#  sharpDARTS: 98.07%, 0.8 GPU days, 1 2080Ti
#  PC-DARTS+c/o: 97.43%, 0.1 GPU days, 1 1080Ti
#  P-DARTS+c/o: 97.50%, 0.3 GPU days, GPU count/type '-'
#  Path-level EAS+c/o: 97.51%, 200 GPU days, GPU count/type '-'
# Survey definition: GPU Days = N x D (N = number of GPUs, D = days spent searching).
# The formula counts GPUs but does not adjust for GPU type/performance.
rows = [
    ("AmoebaNet-B", 3150, 450, "K40"),
    ("NASNet-A", 2000, 500, "P100"),
    ("Block-QNN-Connection", 96, 32, "1080Ti"),
    ("Lemonade", 56, 8, "Titan"),
    ("NAO+random", 200, 200, "V100"),
    ("sharpDARTS", 0.8, 1, "2080Ti"),
    ("PC-DARTS", 0.1, 1, "1080Ti"),
]
types = sorted(set(r[3] for r in rows))
print(f"Distinct GPU types in these 7 Table 3 rows = {len(types)}: {', '.join(types)}")
for name, gpu_days, n, gpu_type in rows:
    print(f"{name}: {gpu_type}, implied days D = GPUdays/N = {gpu_days}/{n} = {gpu_days/n:.4f} days")
print(f"Naive ratio AmoebaNet-B K40-days / PC-DARTS 1080Ti-days = 3150/0.1 = {3150/0.1:.0f}x (different GPU generations, no type adjustment in GPU Days = N x D)")
print("Rows with a GPU-days value but '-' for #GPUs (hardware cannot be identified from Table 3): P-DARTS+c/o 0.3, Path-level EAS+c/o 200")
