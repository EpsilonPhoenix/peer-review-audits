# Verify VOC image count claim
# Paper (Section 4.2): "We train on the set of trainval2007+train2012..." 
# "There are 15k VOC images used for training."
voc2007_trainval = 5011  # PASCAL VOC 2007 trainval official count
voc2012_trainval = 11540 # PASCAL VOC 2012 trainval official count
total = voc2007_trainval + voc2012_trainval
paper_claim = 15000
print(f"VOC2007 trainval: {voc2007_trainval}")
print(f"VOC2012 trainval: {voc2012_trainval}")
print(f"Total: {total}")
print(f"Paper claim: {paper_claim}")
print(f"Difference: {total - paper_claim} images ({(total-paper_claim)/paper_claim*100:.1f}% higher than claimed)")
