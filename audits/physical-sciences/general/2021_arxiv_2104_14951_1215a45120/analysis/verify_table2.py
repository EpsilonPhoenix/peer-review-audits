# Standalone check of Table 2 (Results for 4x SR of general images on DIV2K).
# All numbers below are hardcoded from Table 2 in the paper. No file reads.
# Columns: PSNR (higher better), SSIM (higher better), LPIPS (lower better),
# LR-PSNR (higher better), sigma (higher better).
table2 = {
    "Bicubic":   {"PSNR": 26.70, "SSIM": 0.77, "LPIPS": 0.409, "LR-PSNR": 38.70, "sigma": 0.00},
    "EDSR":      {"PSNR": 28.98, "SSIM": 0.83, "LPIPS": 0.270, "LR-PSNR": 54.89, "sigma": 0.00},
    "RRDB":      {"PSNR": 29.44, "SSIM": 0.84, "LPIPS": 0.253, "LR-PSNR": 49.20, "sigma": 0.00},
    "RankSRGAN": {"PSNR": 26.55, "SSIM": 0.75, "LPIPS": 0.128, "LR-PSNR": 42.33, "sigma": 0.00},
    "ESRGAN":    {"PSNR": 26.22, "SSIM": 0.75, "LPIPS": 0.124, "LR-PSNR": 39.03, "sigma": 0.00},
    "SRFlow":    {"PSNR": 27.09, "SSIM": 0.76, "LPIPS": 0.120, "LR-PSNR": 49.96, "sigma": 5.14},
    "SRDiff":    {"PSNR": 27.41, "SSIM": 0.79, "LPIPS": 0.136, "LR-PSNR": 55.21, "sigma": 6.09},
}

srdiff = table2["SRDiff"]
print(f"SRDiff PSNR={srdiff['PSNR']:.2f} SSIM={srdiff['SSIM']:.2f} LPIPS={srdiff['LPIPS']:.3f} LR-PSNR={srdiff['LR-PSNR']:.2f}")
for name in ("RRDB", "EDSR"):
    other = table2[name]
    print(
        f"{name} exceeds SRDiff by PSNR {other['PSNR'] - srdiff['PSNR']:.2f} dB "
        f"and SSIM {other['SSIM'] - srdiff['SSIM']:.2f}"
    )

# Rank SRDiff (1 = best) on each metric among all 7 rows.
for metric, higher_better in [
    ("PSNR", True), ("SSIM", True), ("LPIPS", False), ("LR-PSNR", True), ("sigma", True)
]:
    ordered = sorted(table2, key=lambda m: table2[m][metric], reverse=higher_better)
    print(f"{metric}: SRDiff rank {ordered.index('SRDiff') + 1} of 7; best={ordered[0]} ({table2[ordered[0]][metric]})")

print(f"SRDiff LPIPS 0.136 vs SRFlow 0.120: {(0.136 - 0.120) / 0.120 * 100:.1f}% higher (worse, lower is better)")
print(f"SRDiff LPIPS 0.136 vs ESRGAN 0.124 and RankSRGAN 0.128: worse than all three generative baselines")
print("Conclusion: SRDiff ranks 1st overall only on LR-PSNR and sigma; warranted claim is best PSNR/SSIM only vs SRFlow/ESRGAN/RankSRGAN/Bicubic, not vs EDSR/RRDB.")
