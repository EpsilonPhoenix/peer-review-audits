import statistics

# Table 7 VOC2010, hard-coded from paper text rows
classes = ["plane","bike","bird","boat","bottle","bus","car","cat","chair","cow","table","dog","horse","motor","person","plant","sheep","sofa","train","tv"]
ours = [.562,.424,.153,.126,.218,.493,.368,.461,.129,.321,.300,.365,.435,.529,.329,.153,.411,.318,.470,.448]
nlpr = [.533,.553,.192,.210,.300,.544,.467,.412,.200,.315,.207,.303,.486,.553,.465,.102,.344,.265,.503,.403]
mit = [.542,.485,.157,.192,.292,.555,.435,.417,.169,.285,.267,.309,.483,.550,.417,.097,.358,.308,.472,.408]
nus = [.491,.524,.178,.120,.306,.535,.328,.373,.177,.306,.277,.295,.519,.563,.442,.096,.148,.279,.495,.384]
uoctti = [.524,.543,.130,.156,.351,.542,.491,.318,.155,.262,.135,.215,.454,.516,.475,.091,.351,.194,.466,.380]
comps=[nlpr,mit,nus,uoctti]
best=[classes[i] for i in range(20) if ours[i]>max(c[i] for c in comps)]
diffs=[(classes[i], round(ours[i]-max(c[i] for c in comps),3)) for i in range(20) if ours[i]>max(c[i] for c in comps)]
print("VOC2010 best classes:", best, len(best))
print("diffs vs best competitor:", diffs, "max", max(d for _,d in diffs))
print("VOC2010 This paper MAP mean:", sum(ours)/20)
print("competitor MAP means:", [round(sum(c)/20,4) for c in comps])

# Upper bound gaps
ss=0.360; gt_ss=0.377; gt_only=0.592
print("GT+SS minus SS:", round(gt_ss-ss,3))
print("GT-only minus SS:", round(gt_only-ss,3), "SS as % of GT-only:", round(100*ss/gt_only,1))
print("GT-only minus GT+SS:", round(gt_only-gt_ss,3))

# Count / MABO inconsistency
print("MABO Table5 vs Fig9 text diff:", round(0.883-0.879,3))
print("SS count 10097 minus GT-augmented 10079:", 10097-10079)

# ILSVRC timing interpretations
print("ILSVRC sequential sum 6.7+1.7+14+0.3*1000 =", 6.7+1.7+14+0.3*1000)
print("ILSVRC if 14 is cumulative feature time: 14+300 =", 14+300)
print("ILSVRC competitor 3.9*1000 =", 3.9*1000)

# Feature dim VOC search: 4000 codebook * (1+4+9+16) cells * 3 descriptors
print("VOC feature dim 4000*30*3 =", 4000*(1+4+9+16)*3)
print("VOC2012 vs VOC2010 MAP diff:", round(0.351-0.350,3))
