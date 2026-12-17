import pymupdf
doc=pymupdf.open("raw/latex/weights_l2.pdf"); page=doc[0]
# axis calibration from text origins: '0' at y=73.0, '.4' at 13.1?? text origin baseline approx center offset; use gridlines drawings horizontal lines in plot area
# Find horizontal line segments spanning plot width
lines=[]
for d in page.get_drawings():
    for item in d["items"]:
        if item[0]=="l":
            p1,p2=item[1],item[2]
            if abs(p1.y-p2.y)<0.01 and abs(p1.x-p2.x)>100:
                lines.append((round(p1.y,2),round(p1.x,1),round(p2.x,1)))
print("horiz long lines (y,x1,x2):", sorted(set(lines)))
# vertical grid? x positions for relative waves from text '-4' x25.8 etc centers approx text origin+2
# Collect small filled/stroked marker subpaths: drawings with rect width 2-4, height 2-4, center in plot area y<140, x>24
marks=[]
for d in page.get_drawings():
    r=d["rect"]; cx=(r.x0+r.x1)/2; cy=(r.y0+r.y1)/2
    if 24<cx<251 and cy<136 and 1.5<r.width<4.5 and 1.5<r.height<4.5:
        marks.append((round(cx,1),round(cy,1),round(r.width,1),round(r.height,1),d.get("fill"),d.get("color")))
marks=sorted(set(marks), key=lambda z:(z[0],z[1],str(z[4]),str(z[5])))
for m in marks: print(m)
