import pymupdf, numpy as np
for name in ["weights_l2","oop_graph","riearn_graph"]:
    doc=pymupdf.open(f"raw/latex/{name}.pdf")
    page=doc[0]
    print("\n==",name, page.rect)
    print("text blocks:")
    for b in page.get_text("dict")["blocks"]:
        if b["type"]==0:
            for l in b["lines"]:
                for s in l["spans"]:
                    print(f"  y={s['origin'][1]:.1f} x={s['origin'][0]:.1f} {s['text']!r} size={s['size']:.1f} color={s['color']}")
    drawings=page.get_drawings()
    print(f"drawings {len(drawings)}")
    rects=[]
    for d in drawings:
        r=d["rect"]
        # bar-like rects small width height >2
        if r.width>1 and r.height>1:
            rects.append((r.x0,r.y0,r.x1,r.y1,d.get("fill"),d.get("color"),d["type"]))
    rects=sorted(rects, key=lambda z:(round(z[0]),z[1]))
    for r in rects[:200]:
        print(f"  rect x0={r[0]:.1f} y0={r[1]:.1f} x1={r[2]:.1f} y1={r[3]:.1f} w={r[2]-r[0]:.1f} h={r[3]-r[1]:.1f} fill={r[4]} col={r[5]}")
