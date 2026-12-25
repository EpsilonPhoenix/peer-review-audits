# Verification: inconsistency in reported 1k-COCO from-scratch AP
# Source: parsed/paper.md, Section 4.2 "Breakdown regime: 1k COCO training images" (body text)
#   "the model with ImageNet pre-training has 9.9 AP \vs the from scratch model's 3.5 AP\@."
# Source: parsed/paper.md, Figure 8 caption
#   "lower validation accuracy (3.4 AP) than the pre-training counterpart (9.9 AP)."

body_text_from_scratch_ap = 3.5  # Section 4.2 body text
figure8_caption_from_scratch_ap = 3.4  # Figure 8 caption
pretrain_ap_body = 9.9
pretrain_ap_caption = 9.9

print("1k-COCO experiment (same setting described in both places):")
print(f"  Body text:  from-scratch AP = {body_text_from_scratch_ap}, pre-train AP = {pretrain_ap_body}")
print(f"  Fig 8 cap.: from-scratch AP = {figure8_caption_from_scratch_ap}, pre-train AP = {pretrain_ap_caption}")
print(f"  Consistent? {body_text_from_scratch_ap == figure8_caption_from_scratch_ap}")
print(f"  Difference (body - caption): {body_text_from_scratch_ap - figure8_caption_from_scratch_ap:.1f} AP points")
