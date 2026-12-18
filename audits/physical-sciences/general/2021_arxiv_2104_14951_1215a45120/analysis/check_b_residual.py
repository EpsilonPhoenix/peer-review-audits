# Standalone check of the residual-prediction comparison in Table 3.
# Row 1: T=100, c=64, residual on. Row 7: T=100, c=64, residual off.
# Order below: PSNR, SSIM, LPIPS, LR-PSNR, training steps.
default = (25.38, 0.74, 0.106, 52.34, 300000)
no_res = (24.88, 0.70, 0.111, 51.90, 600000)
print(f"PSNR difference (on minus off) = {default[0] - no_res[0]:+.2f} dB")
print(f"SSIM difference (on minus off) = {default[1] - no_res[1]:+.2f}")
print(f"LPIPS difference (on minus off) = {default[2] - no_res[2]:+.3f}")
print(f"LR-PSNR difference (on minus off) = {default[3] - no_res[3]:+.2f} dB")
print(f"Training-step ratio (off / on) = {no_res[4] / default[4]:.1f}x")
initial_lr = 2e-4
for label, steps in [("residual on", 300000), ("residual off", 600000)]:
    halvings = (steps - 1) // 100000
    final_lr = initial_lr / (2 ** halvings)
    print(f"{label}: steps={steps}, halvings during training={halvings}, lr after those halvings={final_lr:.3e}")
print("Both residual status and training length/schedule differ between the two rows.")
