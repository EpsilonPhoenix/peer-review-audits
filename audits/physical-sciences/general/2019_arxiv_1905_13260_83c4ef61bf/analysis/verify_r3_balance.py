# Standalone feasibility check for balanced validation sets at the final step.
# All numbers hard-coded from the Datasets section (no file reads).
# ImageNet-1000 final step: 900 old classes, 20,000 stored exemplars, 9:1 exemplar split (10% validation).
val_per_old_imagenet = 20000 / 900 * 0.10
images_per_new_imagenet = 1281167 / 1000
print(f"ImageNet-1000 final step: val_old target per class = {val_per_old_imagenet:.2f}")
print(f"ImageNet-1000 training images available per new class = {images_per_new_imagenet:.2f}")
print(f"ImageNet-1000 val_new can be down-sampled to the val_old count: available/target = {images_per_new_imagenet/val_per_old_imagenet:.1f}x")
print(f"ImageNet-1000 stage-1 exemplars used at 9:1 = {20000*0.9:.0f} of 20000 stored")
# Celeb-10000 final step: 9000 old classes, 50,000 stored exemplars, 4:1 exemplar split (20% validation).
val_per_old_celeb = 50000 / 9000 * 0.20
images_per_new_celeb = 293052 / 10000
print(f"Celeb-10000 final step: val_old target per class = {val_per_old_celeb:.2f}")
print(f"Celeb-10000 training images available per new class (average) = {images_per_new_celeb:.2f}")
print(f"Celeb-10000 val_new can be down-sampled to the val_old count: available/target = {images_per_new_celeb/val_per_old_celeb:.1f}x")
print(f"Celeb-10000 stage-1 exemplars used at 4:1 = {50000*0.8:.0f} of 50000 stored")
print("Conclusion: balanced val_new is implementable by matching the val_old per-class count; no proportional 10%/20% slice of new-class images is required.")
