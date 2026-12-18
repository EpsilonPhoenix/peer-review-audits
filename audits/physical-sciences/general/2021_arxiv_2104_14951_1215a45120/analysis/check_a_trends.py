# Standalone check of Table 3 ablation trends (CelebA 8x face SR).
# Values transcribed from Table 3: order is PSNR, SSIM, LPIPS, LR-PSNR.
# LPIPS is better when lower; the other three are better when higher.
t_rows = {
    25: (25.12, 0.71, 0.109, 52.17),
    100: (25.38, 0.74, 0.106, 52.34),
    200: (25.41, 0.74, 0.106, 52.31),
    1000: (25.43, 0.75, 0.105, 52.35),
}
c_rows = {
    32: (25.15, 0.72, 0.108, 52.20),
    64: (25.38, 0.74, 0.106, 52.34),
    128: (25.40, 0.74, 0.106, 52.37),
}

def changes(rows, keys, label):
    print(label)
    for a, b in zip(keys, keys[1:]):
        d = [rows[b][i] - rows[a][i] for i in range(4)]
        improved = int(d[0] > 0) + int(d[1] > 0) + int(d[2] < 0) + int(d[3] > 0)
        flat = int(d[0] == 0) + int(d[1] == 0) + int(d[2] == 0) + int(d[3] == 0)
        worsened = 4 - improved - flat
        print(f"{a}->{b}: dPSNR={d[0]:+.2f} dSSIM={d[1]:+.2f} dLPIPS={d[2]:+.3f} dLR-PSNR={d[3]:+.2f} improved={improved} flat={flat} worsened={worsened}")

changes(t_rows, [25, 100, 200, 1000], "Diffusion steps T (c=64, residual on):")
changes(c_rows, [32, 64, 128], "Channel size c (T=100, residual on):")
print(f"T=100 to T=1000 total PSNR gain = {t_rows[1000][0] - t_rows[100][0]:+.2f} dB")
print(f"c=64 to c=128 total PSNR gain = {c_rows[128][0] - c_rows[64][0]:+.2f} dB")
