import pymupdf
doc=pymupdf.open("raw/latex/weights_l2.pdf"); page=doc[0]
for d in page.get_drawings():
    r=d["rect"]; cx=(r.x0+r.x1)/2; cy=(r.y0+r.y1)/2
    if cy>155 and r.width>1 and r.height>1 and r.width<6:
        print(f"legend marker cx={cx:.1f} cy={cy:.1f} w={r.width:.1f} h={r.height:.1f} fill={d.get('fill')} col={d.get('color')}")
print("--- plot markers converted ---")
# gridlines: 0 at71.33, scale151.65/unit ; x centers:
xs={-4:28.5,-3:59.7,-2:90.9,-1:122.0,0:153.2,1:184.4,2:215.5,3:246.7}
inv={v:k for k,v in xs.items()}
for d in page.get_drawings():
    r=d["rect"]; cx=(r.x0+r.x1)/2; cy=(r.y0+r.y1)/2
    if cy<136 and 1.5<r.width<4.5 and 1.5<r.height<4.5 and d.get("color") is not None:
        # nearest x
        l=min(xs, key=lambda k: abs(xs[k]-cx))
        if abs(xs[l]-cx)<2:
            w=(71.33-cy)/151.65
            print(f"l={l:+d} cx={cx:.1f} cy={cy:.1f} weight={w:+.3f} size={r.width:.1f}x{r.height:.1f} col={d.get('color')}")
