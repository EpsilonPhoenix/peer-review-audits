# Table 5: Felzenszwalb et al. [12] uses 100,352 boxes per class; Quality uses 10,097 class-independent boxes.
# Text claims [12] uses "at least a factor of 10 more object locations" than Quality. There are 20 Pascal classes.
per_class_12 = 100352
quality = 10097
n_classes = 20
direct = per_class_12 / quality
total_12 = n_classes * per_class_12
total_ratio = total_12 / quality
print(f"direct per-class ratio 100352/10097 = {direct:.4f}")
print(f"20-class total for [12] = {total_12}")
print(f"total ratio {total_12}/{quality} = {total_ratio:.2f}")
