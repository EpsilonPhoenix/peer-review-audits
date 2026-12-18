import hashlib
import zlib
import numpy as np

# Average heatmap file sizes (bytes, JPEG quality 75) printed in Section IV-B.
sizes = {
    "VGG-16": {"Occ": 698.4, "IG": 5795.0, "LRP": 1828.3},
    "ResNet-50": {"Occ": 693.6, "IG": 5978.0, "LRP": 2928.2},
}
for model, vals in sizes.items():
    print(model, "IG/Occ =", round(vals["IG"] / vals["Occ"], 2),
          "LRP/Occ =", round(vals["LRP"] / vals["Occ"], 2))

# Same-size 224x224 single-channel heatmaps. Compression rewards redundancy:
# a blank map (no information) is smallest; unstructured noise is largest.
rng_bytes = b"".join(hashlib.sha256(str(i).encode()).digest() for i in range(4704))
noise = np.frombuffer(rng_bytes[: 224 * 224], dtype=np.uint8).reshape(224, 224)
blank = np.zeros((224, 224), dtype=np.uint8)
yy, xx = np.mgrid[0:224, 0:224]
blob = (np.exp(-(((xx - 112) ** 2 + (yy - 112) ** 2) / (2 * 30.0 ** 2))) * 255).astype(np.uint8)
for name, arr in [("blank_no_information", blank),
                  ("smooth_informative_blob", blob),
                  ("random_noise", noise)]:
    print(name, len(zlib.compress(arr.tobytes(), 9)))
