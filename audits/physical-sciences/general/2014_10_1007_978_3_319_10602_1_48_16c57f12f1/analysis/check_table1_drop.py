# Standalone check of Table 1 average scores in the paper.
# Table 1 reported averages: PASCAL-trained model 29.6 on PASCAL VOC 2012 and 16.9 on MS COCO;
# COCO-trained model 26.8 on PASCAL VOC 2012 and 19.1 on MS COCO.
p_pascal = 29.6
p_coco = 16.9
c_pascal = 26.8
c_coco = 19.1

p_ratio = p_pascal / p_coco
c_ratio = c_pascal / c_coco
p_drop = p_pascal - p_coco
c_drop = c_pascal - c_coco

print(f"PASCAL-trained ratio = {p_ratio:.3f}, absolute drop = {p_drop:.1f}, percent drop = {100*p_drop/p_pascal:.1f}%")
print(f"COCO-trained ratio = {c_ratio:.3f}, absolute drop = {c_drop:.1f}, percent drop = {100*c_drop/c_pascal:.1f}%")
print(f"COCO-trained absolute drop is {100*(p_drop-c_drop)/p_drop:.1f}% smaller than PASCAL-trained drop")
print(f"COCO-trained ratio is {100*(2.0-c_ratio)/2.0:.1f}% below 2.0")
