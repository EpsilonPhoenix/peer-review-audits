# Dataset totals hard-coded from the Datasets section of the paper.
# ImageNet-1000 final step: 900 old classes, 20,000 stored exemplars, 9:1 split (10% validation).
val_old_imagenet = 20000/900*0.10
val_new_imagenet = (1281167/1000)*0.10
print(f"ImageNet final step validation per old class (9:1 on exemplars) = {val_old_imagenet:.2f}")
print(f"ImageNet validation per new class if 10% of new-class training images = {val_new_imagenet:.2f}")
print(f"Ratio new/old per-class validation = {val_new_imagenet/val_old_imagenet:.1f}")
print(f"ImageNet exemplars used for stage-1 training at 9:1 = {20000*0.9:.0f} of 20000 stored")
# Celeb-10000 final step: 9000 old classes, 50,000 stored exemplars, 4:1 split (20% validation).
val_old_celeb = 50000/9000*0.20
val_new_celeb = (293052/10000)*0.20
print(f"Celeb final step validation per old class (4:1 on exemplars) = {val_old_celeb:.2f}")
print(f"Celeb validation per new class if 20% of new-class training images = {val_new_celeb:.2f}")
print(f"Ratio new/old per-class validation = {val_new_celeb/val_old_celeb:.2f}")
print(f"Celeb exemplars used for stage-1 training at 4:1 = {50000*0.8:.0f} of 50000 stored")
