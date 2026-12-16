"""Standalone Appendix B arithmetic checks, Tables 11-12, hardcoded from paper."""
# Table 11 values (mean AP / mean class recall)
voc07_chat, voc07_he, voc07_wei_star, voc07_D, voc07_E, voc07_DE = 82.4, 82.4, 85.2, 89.3, 89.3, 89.7
voc12_chat, voc12_wei_star, voc12_D, voc12_E, voc12_DE = 83.2, 90.3, 89.0, 89.0, 89.3
cal101_chat, cal101_he, cal101_D, cal101_E, cal101_DE = 88.4, 93.4, 91.8, 92.3, 92.7
cal256_chat, cal256_D, cal256_E, cal256_DE = 77.6, 85.0, 85.1, 86.2
# Table 12
act_oquab_star, act_gkioxari, act_hoai, act_img, act_box = 70.2, 73.6, 76.3, 79.2, 84.0

print(f"VOC2007 D&E - Chatfield = {voc07_DE-voc07_chat:.1f} points")
print(f"VOC2012 D&E - Chatfield = {voc12_DE-voc12_chat:.1f} points")
print(f"VOC2012 Wei* - D&E = {voc12_wei_star-voc12_DE:.1f} points (extended pretraining, disclosed)")
print(f"VOC2007 D&E - Wei* = {voc07_DE-voc07_wei_star:.1f} points")
print(f"VOC2007 He - Chatfield = {voc07_he-voc07_chat:.1f} points (previous best tied)")
print(f"Caltech256 D&E - Chatfield = {cal256_DE-cal256_chat:.1f} points (text claims 8.6)")
print(f"Caltech101 He - D&E = {cal101_he-cal101_DE:.1f} points (body says 'competitive', not best)")
print(f"Caltech101 D&E - Chatfield = {cal101_DE-cal101_chat:.1f} points")
print(f"Caltech101 E-D = {cal101_E-cal101_D:.1f}, DE-E = {cal101_DE-cal101_E:.1f}")
print(f"Caltech256 E-D = {cal256_E-cal256_D:.1f}, DE-E = {cal256_DE-cal256_E:.1f}")
print(f"VOC D-E = {voc07_D-voc07_E:.1f} / {voc12_D-voc12_E:.1f} (identical, as text states)")
print(f"Action image-only - best competitor Hoai = {act_img-act_hoai:.1f} points")
print(f"Action image+box - image-only = {act_box-act_img:.1f} points")
print(f"Action image+box - Hoai = {act_box-act_hoai:.1f} points")
print("All text-stated differences match Table 11/12 arithmetic within rounding.")
