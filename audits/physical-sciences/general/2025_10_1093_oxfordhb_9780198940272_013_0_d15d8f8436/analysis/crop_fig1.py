import pymupdf
doc=pymupdf.open("raw/paper.pdf")
page=doc[5]
# Figure region approx x 90-660? page rect
print(page.rect)
clip=pymupdf.Rect(120,350,550,650)
pix=page.get_pixmap(dpi=300, clip=clip)
pix.save("analysis/fig1_crop.png")
print("saved crop", pix.w, pix.h)
# Try extracting vector text via get_text rawdict - figure labels may be paths not text. Check drawings text?
# OCR? no. Just image.
