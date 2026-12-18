# Paper values: Table 5 Quality recall=0.991; Table 6 Quality recall=0.904.
# The paper defines MABO as the mean ABO over all classes and defines recall only by the
# overlap>0.5 criterion; it does not state whether the single tabled recall is pooled over
# all objects or averaged over classes. The illustrative example below (not paper data)
# shows the two definitions are not equivalent when class sizes differ.
sizes = [900, 100]
recalls = [0.99, 0.80]
pooled = sum(s * r for s, r in zip(sizes, recalls)) / sum(sizes)
class_mean = sum(recalls) / len(recalls)
print("Paper tabled Quality recall: boxes=0.991 regions=0.904")
print(f"Illustrative pooled recall = {pooled:.3f}")
print(f"Illustrative mean-of-class recalls = {class_mean:.3f}")
print(f"Illustrative difference = {pooled - class_mean:.3f}")
