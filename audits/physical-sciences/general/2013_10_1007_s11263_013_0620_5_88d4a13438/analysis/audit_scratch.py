import math

print("=== Single strategy Table5 vs text ===")
t_rec,t_mabo,t_n=0.840,0.690,289
x_rec,x_mabo,x_n=0.875,0.698,286
print(f"recall diff text-table={x_rec-t_rec:.3f} rel={(x_rec-t_rec)/t_rec:.2%}")
print(f"MABO diff={x_mabo-t_mabo:.3f}")
print(f"n diff={x_n-t_n}")

print("\n=== Factor 10 [12] vs Quality ===")
print(f"per-class ratio 100352/10097={100352/10097:.4f}")
print(f"total 20-class ratio {20*100352/10097:.2f} total={20*100352}")
print(f"[34] per-class 10000 vs 10097 ratio={10000/10097:.4f}; total ratio={20*10000/10097:.2f}")
print(f"[16] 200 per class total={20*200} vs Fast 2134 ratio total/2134={20*200/2134:.3f} per-class budget ratio 2134/200={2134/200:.2f}")

print("\n=== Runtime ratios Table6 ===")
times={'[4]':432,'[9]':226,'[3]':64,'Single':0.7,'Fast':3.8,'Quality':17}
for name,t in [('[4]',432),('[9]',226)]:
    print(name, f"vs Fast {t/3.8:.2f}", f"vs Quality {t/17:.2f}")
print("full range", min(226/17,432/17,226/3.8,432/3.8), max(226/17,432/17,226/3.8,432/3.8))
print("using Table4 box times Fast3.79 Quality17.15:", 432/3.79,226/3.79,432/17.15,226/17.15)

print("\n=== Table6 combo sums ===")
print("[4,9]+Fast regions",697+2167+3574,"vs 6438; time",432+226+3.8,"vs 662")
print("[4,9]+Quality regions",697+2167+22491,"vs 25355; time",432+226+17,"vs 675")
print("extra regions Quality combo",25355-22491,(25355-22491)/22491)
print("extra time",675-17,(675-17)/17)

print("\n=== Without-bike SD implied bike ABO ===")
def implied(mean,sd,sd19,n=20,pop=True):
    # pop: SS=n*var ; sample SS=(n-1)*var ; SS19 = SS - n/(n-1)*(b-mean)^2 ??? derive via relation SS19_wrt_mean19 = SStot_wrt_mean - n/(n-1)*(b-mean)^2? check: decomposition
    if pop:
        ss=n*sd**2; ss19=(n-1)*sd19**2
    else:
        ss=(n-1)*sd**2; ss19=(n-2)*sd19**2
    d2=(ss-ss19)*(n-1)/n
    d=math.sqrt(d2)
    return mean-d, mean+d
print("Quality pop",implied(0.730,0.093,0.058,pop=True),"sample",implied(0.730,0.093,0.058,pop=False))
print("[9] pop",implied(0.679,0.108,0.100,pop=True),"sample",implied(0.679,0.108,0.100,pop=False))

print("\n=== MABO [12] vs Quality diff ===")
print("diff",0.879-0.829)
# if +- SD across 20 classes unpaired
se=math.sqrt(0.039**2/20+0.052**2/20)
print("unpaired SE if SD/20 classes",se,"t",(0.879-0.829)/se)
print("if +- were SE diff/SE", (0.879-0.829)/math.sqrt(0.039**2+0.052**2))

print("\n=== micro vs macro illustrative ===")
# classes sizes and recalls illustrative only
sizes=[900,100]; rec=[0.99,0.80]
micro=sum(s*r for s,r in zip(sizes,rec))/sum(sizes)
macro=sum(rec)/len(rec)
print(f"micro={micro:.3f} macro={macro:.3f} diff={micro-macro:.3f}")
