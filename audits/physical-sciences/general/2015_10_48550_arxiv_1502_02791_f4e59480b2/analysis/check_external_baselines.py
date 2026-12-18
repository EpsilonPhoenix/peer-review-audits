import math
# Means/SEs copied from Tables 1-2. Paper-defined comparison/baseline methods:
# TCA, GFK, CNN, LapCNN, DDC (Sec 4.1). DAN7/DAN8/DANSK are DAN variants, excluded here.
T1_EXT = {
 "TCA": [(21.5,0.0),(50.1,0.0),(58.4,0.0),(11.4,0.0),(8.0,0.0),(14.6,0.0)],
 "GFK": [(19.7,0.0),(49.7,0.0),(63.1,0.0),(10.6,0.0),(7.9,0.0),(15.8,0.0)],
 "CNN": [(61.6,0.5),(95.4,0.3),(99.0,0.2),(63.8,0.5),(51.1,0.6),(49.8,0.4)],
 "LapCNN": [(60.4,0.3),(94.7,0.5),(99.1,0.2),(63.1,0.6),(51.6,0.4),(48.2,0.5)],
 "DDC": [(61.8,0.4),(95.0,0.5),(98.5,0.4),(64.4,0.3),(52.1,0.8),(52.2,0.4)],
}
T1_DAN = [(68.5,0.4),(96.0,0.3),(99.0,0.2),(67.0,0.4),(54.0,0.4),(53.1,0.3)]
T2_EXT = {
 "TCA": [(42.7,0.0),(34.1,0.0),(35.4,0.0),(54.7,0.0),(50.5,0.0),(50.3,0.0)],
 "GFK": [(41.4,0.0),(26.4,0.0),(36.4,0.0),(56.2,0.0),(43.7,0.0),(42.0,0.0)],
 "CNN": [(83.8,0.3),(76.1,0.5),(80.8,0.4),(91.1,0.2),(83.1,0.3),(89.0,0.3)],
 "LapCNN": [(83.6,0.6),(77.8,0.5),(80.6,0.4),(92.1,0.3),(81.6,0.4),(87.8,0.4)],
 "DDC": [(84.3,0.5),(76.9,0.4),(80.5,0.2),(91.3,0.3),(85.5,0.3),(89.1,0.3)],
}
T2_DAN = [(86.0,0.5),(81.5,0.3),(82.0,0.4),(92.0,0.3),(92.0,0.4),(90.5,0.2)]
def nearest(ext, dan, j):
    name = max(ext, key=lambda m: ext[m][j][0])
    return name, ext[name][j]
total_sig=total_top=noneasy_sig=noneasy_total=0
for label, tasks, ext, dan in [("Table1",["A->W","D->W","W->D","A->D","D->A","W->A"],T1_EXT,T1_DAN),("Table2",["A->C","W->C","D->C","C->A","C->W","C->D"],T2_EXT,T2_DAN)]:
    sig=top=0
    for j,task in enumerate(tasks):
        rname,rval=nearest(ext,dan,j)
        z=(dan[j][0]-rval[0])/math.sqrt(dan[j][1]**2+rval[1]**2)
        if dan[j][0]>rval[0]: top+=1
        if z>1.96: sig+=1
        easy_exempt = (label=="Table1" and task in ("D->W","W->D"))
        if not easy_exempt:
            noneasy_total+=1
            if z>1.96: noneasy_sig+=1
        print(f"{label} {task}: DAN {dan[j][0]:.1f}+/-{dan[j][1]:.1f} vs nearest baseline {rname} {rval[0]:.1f}+/-{rval[1]:.1f} z={z:+.2f}")
    print(f"{label} vs baselines only: top {top}/6, z>1.96 {sig}/6")
    total_sig+=sig; total_top+=top
print(f"Combined vs baselines only: top {total_top}/12, z>1.96 {total_sig}/12")
print(f"Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 {noneasy_sig}/{noneasy_total}")
