# Standalone checks hardcoded from paper Tables 3,4,6,7,11,12 and text (no local file reads)
# C4 COCO test-dev, COCO train
fast_coco = (39.3, 19.3)
faster_coco = (42.1, 21.5)
print("C4 mAP@0.5 diff:", round(faster_coco[0]-fast_coco[0],10), "expected 2.8")
print("C4 mAP@[.5,.95] diff:", round(faster_coco[1]-fast_coco[1],10), "expected 2.2")
print("C4 val diffs:", round(41.5-38.6,10), round(21.2-18.9,10))
print("C4 trainval-train:", round(42.7-42.1,10), round(21.9-21.5,10))
print("C4 reported Fast vs impl mAP@.5:", round(39.3-35.9,10), "mAP@[.5,.95]:", round(19.3-19.7,10))
# C5
print("C5 78.8-73.2:", round(78.8-73.2,10), "expected 5.6")
print("C5 COCO-only vs VOC-only 2007:", round(76.1-73.2,10), "2012:", round(73.0-70.4,10))
print("C5 COCO+VOC vs VOC-only 2012:", round(75.9-70.4,10))
# Cross-table consistency Table12 vs Tables3/4
t12 = {"VOC07_2007":69.9,"VOC07_2012":67.0,"VOC07+12_2007":73.2,"VOC07++12_2012":70.4,
       "COCO_2007":76.1,"COCO_2012":73.0,"COCO+VOC07+12_2007":78.8,"COCO+VOC07++12_2012":75.9}
t3 = {"VOC07_2007":69.9,"VOC07+12_2007":73.2,"COCO+VOC07+12_2007":78.8}
t4 = {"VOC07_2012":67.0,"VOC07++12_2012":70.4,"COCO+VOC07++12_2012":75.9}
for k,v in {**t3,**t4}.items():
    print(f"cross-table {k}: Table12={t12[k]} Table3/4={v} match={t12[k]==v}")
# Per-class means Table6 COCO+07+12 and Table7 COCO+07++12 (2007/2012 rows relevant to C5)
voc2007_coco = [84.3,82.0,77.7,68.9,65.7,88.1,88.4,88.9,63.6,86.3,70.8,85.9,87.6,80.1,82.3,53.6,80.4,75.8,86.6,78.9]
voc2012_coco = [87.4,83.6,76.8,62.9,59.6,81.9,82.0,91.3,54.9,82.6,59.0,89.0,85.5,84.7,84.1,52.2,78.9,65.5,85.4,70.2]
print(f"VOC2007 COCO+07+12 per-class mean={sum(voc2007_coco)/20:.4f} rounds to {round(sum(voc2007_coco)/20,1)} reported 78.8")
print(f"VOC2012 COCO+07++12 per-class mean={sum(voc2012_coco)/20:.4f} rounds to {round(sum(voc2012_coco)/20,1)} reported 75.9")
# Best per category VOC2007: COCO row vs max of other 5 rows in Table6
others2007 = [
 [74.5,78.3,69.2,53.2,36.6,77.3,78.2,82.0,40.7,72.7,67.9,79.6,79.2,73.0,69.0,30.1,65.4,70.2,75.8,65.8],
 [77.0,78.1,69.3,59.4,38.3,81.6,78.6,86.7,42.8,78.8,68.9,84.7,82.0,76.6,69.9,31.8,70.1,74.8,80.4,70.4],
 [74.1,77.2,67.7,53.9,51.0,75.1,79.2,78.9,50.7,78.0,61.1,79.1,81.9,72.2,75.9,37.2,71.4,62.5,77.4,66.4],
 [70.0,80.6,70.1,57.3,49.9,78.2,80.4,82.0,52.2,75.3,67.2,80.3,79.8,75.0,76.3,39.1,68.3,67.3,81.1,67.6],
 [76.5,79.0,70.9,65.5,52.1,83.1,84.7,86.4,52.0,81.9,65.7,84.8,84.6,77.5,76.7,38.8,73.6,73.9,83.0,72.6],
]
best_all = all(voc2007_coco[i] > max(o[i] for o in others2007) for i in range(20))
print("VOC2007 COCO+07+12 best in all 20 categories:", best_all)
# Protocol arithmetic in COCO section
print("COCO minibatch RPN 8 GPUs x1 =", 8*1, "Fast R-CNN 8x2 =", 8*2)
print("COCO anchors 3 ratios x 4 scales =", 3*4)
