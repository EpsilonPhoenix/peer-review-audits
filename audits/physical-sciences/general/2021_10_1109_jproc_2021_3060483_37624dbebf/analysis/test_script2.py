import numpy as np

# Paper geometry: Occlusion uses 32x32 patches; Integrated Gradients is pixel-wise.
# Pixel-flipping removes pixels one by one and imputes them by simple inpainting.
# Same pixel count, two spatial arrangements (scattered vs one contiguous block):
H = W = 64
yy, xx = np.mgrid[0:H, 0:W].astype(float)
orig = 128.0 + 60.0 * np.sin(xx / 3.0) + 60.0 * np.cos(yy / 4.0)

def neighbour_mean(img):
    p = np.pad(img, 1, mode="edge")
    return 0.25 * (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:])

# 256 scattered pixels, none adjacent to another removed pixel
scattered = np.zeros((H, W), dtype=bool)
scattered[::4, ::4] = True

# 256 pixels as one contiguous 16x16 block
block = np.zeros((H, W), dtype=bool)
block[24:40, 24:40] = True

# Scattered: fill each removed pixel from its (still present) neighbours
filled_s = orig.copy()
filled_s[scattered] = neighbour_mean(orig)[scattered]

# Block: iterative neighbour-averaging (diffusion) inpainting of the hole
filled_b = orig.copy()
filled_b[block] = 128.0
for _ in range(3000):
    avg = neighbour_mean(filled_b)
    filled_b[block] = avg[block]

mse_s = float(np.mean((filled_s[scattered] - orig[scattered]) ** 2))
mse_b = float(np.mean((filled_b[block] - orig[block]) ** 2))
print("scattered_pixels", int(scattered.sum()), "block_pixels", int(block.sum()))
print("inpainting_MSE_scattered", round(mse_s, 3))
print("inpainting_MSE_block", round(mse_b, 3))
print("block_to_scattered_MSE_ratio", round(mse_b / mse_s, 2))
