import pymupdf
doc=pymupdf.open("raw/paper.pdf")
page=doc[5]
# figure rect estimate from page image: x ~135-505, y ~395-615 (in points, page 612x792)
# crop quadrants
regions={
 "fig_left": pymupdf.Rect(120,380,320,630),
 "fig_mid": pymupdf.Rect(290,380,470,630),
 "fig_right": pymupdf.Rect(440,380,560,630),
 "fig_top": pymupdf.Rect(120,380,560,500),
 "fig_bottom": pymupdf.Rect(120,480,560,630),
}
for name,clip in regions.items():
    pix=page.get_pixmap(dpi=300, clip=clip)
    pix.save(f"analysis/{name}.png")
    print(name, pix.w, pix.h)
