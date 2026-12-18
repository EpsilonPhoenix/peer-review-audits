import pymupdf
doc=pymupdf.open("raw/paper.pdf")
page=doc[5]  # page 6
pix=page.get_pixmap(dpi=200)
pix.save("analysis/page6.png")
print("saved", pix.w, pix.h)
# also text dict
d=page.get_text("dict")
for b in d["blocks"]:
    if b["type"]==0:
        txt="".join(s["text"] for l in b["lines"] for s in l["spans"])
        print(b["bbox"], repr(txt[:300]))
    else:
        print("IMAGE BLOCK", b["bbox"], b.get("width"), b.get("height"))
print("drawings count", len(page.get_drawings()))
