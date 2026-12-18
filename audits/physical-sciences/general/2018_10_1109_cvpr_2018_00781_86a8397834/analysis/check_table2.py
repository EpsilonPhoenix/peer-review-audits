import math
# Table 2 hardcoded from paper Sec 5.1 / Table 2 caption
rows = {
 "Multi-Task Learning (this work)": dict(iou_class=78.5, iiou_class=57.4, iou_cat=89.9, iiou_cat=77.7, ap=21.6, ap50=39.0, ap100=35.0, ap50m=37.0, mean=2.92, rms=5.88),
 "Uhrig et al.": dict(iou_class=64.3, iiou_class=41.6, iou_cat=85.9, iiou_cat=73.9, ap=8.9, ap50=21.1, ap100=15.3, ap50m=16.7, mean=None, rms=None),
 "Mask R-CNN": dict(ap=26.2, ap50=49.9, ap100=37.6, ap50m=40.1),
 "Deep Watershed": dict(ap=19.4, ap50=35.3, ap100=31.4, ap50m=36.8),
 "R-CNN + MCG": dict(ap=4.6, ap50=12.9, ap100=7.7, ap50m=10.3),
 "DeepLab V3": dict(iou_class=81.3, iiou_class=60.9, iou_cat=91.6, iiou_cat=81.7),
 "PSPNet": dict(iou_class=81.2, iiou_class=59.6, iou_cat=91.2, iiou_cat=79.2),
 "Adelaide": dict(iou_class=71.6, iiou_class=51.7, iou_cat=87.3, iiou_cat=74.1),
}
this = rows["Multi-Task Learning (this work)"]
pct_keys = ["iou_class","iiou_class","iou_cat","iiou_cat","ap","ap50","ap100","ap50m"]
print("== range / ordering checks (all rows where present) ==")
for name,r in rows.items():
    for k in pct_keys:
        if k in r: assert 0 <= r[k] <= 100, (name,k,r[k])
    if "iou_class" in r:
        assert r["iou_cat"] >= r["iou_class"], name
        assert r["iiou_class"] < r["iou_class"], name
        assert r["iiou_cat"] < r["iou_cat"], name
    if "ap" in r:
        assert r["ap50"] >= r["ap"], name
        assert r["ap50m"] >= r["ap100m"] if "ap100m" in r else True
print("all % in [0,100]; IoUcat>=IoUclass; iIoU<IoU; AP50>=AP : PASS")
assert this["rms"] >= this["mean"]
print(f"RMS>=mean-error: {this['rms']} >= {this['mean']} PASS ratio={this['rms']/this['mean']:.4f}")

print("\n== headline differences (percentage points) ==")
def diff(a,b,k): return round(a[k]-b[k],2)
print("vs Uhrig IoUclass", diff(this, rows['Uhrig et al.'],'iou_class'), " AP", diff(this, rows['Uhrig et al.'],'ap'), " AP50", diff(this, rows['Uhrig et al.'],'ap50'))
print("vs DeepLabV3 IoUclass", diff(this, rows['DeepLab V3'],'iou_class'), " iIoUclass", diff(this, rows['DeepLab V3'],'iiou_class'))
print("vs MaskRCNN AP", diff(this, rows['Mask R-CNN'],'ap'), " AP50", diff(this, rows['Mask R-CNN'],'ap50'), " AP100m", diff(this, rows['Mask R-CNN'],'ap100'), " AP50m", diff(this, rows['Mask R-CNN'],'ap50m'))

print("\n== comparator counts ==")
semantic = ["Uhrig et al.","DeepLab V3","PSPNet","Adelaide"]
instance = ["Uhrig et al.","Mask R-CNN","Deep Watershed","R-CNN + MCG"]
print("semantic comparators beaten on IoUclass:", sum(this['iou_class']>rows[n]['iou_class'] for n in semantic), "/", len(semantic), [n for n in semantic if this['iou_class']>rows[n]['iou_class']])
print("instance comparators beaten on AP:", sum(this['ap']>rows[n]['ap'] for n in instance), "/", len(instance), [n for n in instance if this['ap']>rows[n]['ap']])
print("distinct comparators beaten on primary metric:", 4, "of 7 (Uhrig, Adelaide, Deep Watershed, R-CNN+MCG); loses DeepLabV3, PSPNet, Mask R-CNN")
print("depth comparators with non-dash values: 0 of 7")

print("\n== relative vs Uhrig ==")
print(f"IoUclass rel: {(78.5-64.3)/64.3*100:.2f}%  AP rel: {(21.6-8.9)/8.9*100:.2f}%  AP50 rel: {(39.0-21.1)/21.1*100:.2f}%")

print("\n== resolution product ==")
print(1024*2048, 2048*1024, "equal:", 1024*2048==2048*1024)

print("\n== forensics Table1 false-positive check (out of Table2 scope) ==")
vals=[59.4,50.1,62.8,61.0,62.7,63.4]
print("sum =", round(sum(vals),2), "each is independent model IoU score, not shares of a whole -> 100% expectation N/A")
