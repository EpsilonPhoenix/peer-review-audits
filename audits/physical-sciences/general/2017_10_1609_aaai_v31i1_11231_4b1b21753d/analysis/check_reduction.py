# Reduction-A output depth = channels carried by the pooling branch
# (equal to the stem depth feeding the module) + the m-branch filters
# + the n-branch filters (Figure 7 structure; Table 1 gives m and n).
# The residual blocks' final 1x1 expansion must return exactly that
# depth so it can be added to the input (Section 3.2 of the paper).
# Hardcoded values extracted from the paper:
#   Inception-v4:        stem 384 (Figure 3), m=256, n=384 (Table 1),
#                        Reduction-A output 1024 (Figure 9)
#   Inception-ResNet-v1: stem 256 (Figure 14), m=256, n=384 (Table 1),
#                        expansion printed as 896 (Figure 11)
#   Inception-ResNet-v2: stem 384 (Figure 3), m=384, n=384 (Table 1),
#                        expansion printed as 1154 (Figure 17)
variants = [
    ("Inception-v4", 384, 256, 384, 1024),
    ("Inception-ResNet-v1", 256, 256, 384, 896),
    ("Inception-ResNet-v2", 384, 384, 384, 1154),
]

for name, stem, m, n, printed in variants:
    computed = stem + m + n
    diff = printed - computed
    print(f"{name}: stem {stem} + m {m} + n {n} = {computed}; "
          f"printed expansion size = {printed}; printed minus required = {diff}")

print("The first two variants match exactly, confirming the formula. "
      "For Inception-ResNet-v2 the printed 1154 differs from the required "
      "1152 by 2 channels, so the printed expansion cannot be added to "
      "the 1152-channel input as the paper's own design requires.")
