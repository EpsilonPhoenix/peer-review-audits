"""Local exploratory audit of the two qualitative comparison figures.

Reads the figure PDFs embedded in the paper source and reports:
- embedded pixel size and displayed size of every panel group
- mean absolute pixel difference between consecutive sampled frames (a crude
  frame-change measure, NOT a measure of coherent motion)
This file is exploratory only; the submission scripts are self-contained.
"""
import pymupdf
import numpy as np
from collections import Counter

BASE = "raw/latex/figures/{}.pdf"

def analyze(name):
    doc = pymupdf.open(BASE.format(name))
    infos = doc[0].get_image_info(xrefs=True)
    groups = Counter()
    rows = {}
    for im in infos:
        x0, y0, x1, y1 = im["bbox"]
        groups[(im["width"], im["height"], round(x1 - x0, 1), round(y1 - y0, 1))] += 1
        key = next((k for k in rows if abs(k - y0) < 8), y0)
        rows.setdefault(key, []).append(im)
    print(f"\n== {name}")
    for (w, h, dw, dh), n in sorted(groups.items()):
        print(f"embedded {w}x{h} displayed {dw}x{dh}pt count={n} "
              f"pixel_ratio={w/h:.4f} area_ratio={(w*h)/(256*256):.2f}x256sq")
    labels = {
        "compare_with_make_a_video": ["Make robot", "ModelScope robot", "Make dog",
                                      "ModelScope dog", "Make industrial", "ModelScope industrial"],
        "compare_with_imagen": ["Imagen goldendoodle", "ModelScope goldendoodle",
                                "Imagen giraffe/microwave", "ModelScope giraffe/microwave",
                                "Imagen bicycle/boat", "ModelScope bicycle/boat"],
    }[name]
    for lab, y in zip(labels, sorted(rows)):
        frames = []
        for im in sorted(rows[y], key=lambda z: z["bbox"][0]):
            pix = pymupdf.Pixmap(doc, im["xref"])
            if pix.n > 3:
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            frames.append(np.frombuffer(pix.samples, dtype=np.uint8)
                          .reshape(pix.h, pix.w, pix.n)[:, :, :3].astype(float))
        mad = [float(np.mean(np.abs(frames[i + 1] - frames[i]))) for i in range(len(frames) - 1)]
        print(f"{lab:28s} mean_abs_frame_change={np.mean(mad):6.2f} "
              f"per-step={[round(m, 2) for m in mad]}")

for n in ["compare_with_make_a_video", "compare_with_imagen"]:
    analyze(n)
