# Standalone verification: semantic ablation scores in the main-text ablation
# table ("Semantic Instance Segmentation Transfer Ablation") vs the appendix
# per-class ablation table ("Ablation Study on Semantic Segmentation of
# Static Objects", static objects, 120 images). All numbers hardcoded from
# the paper. No file reads. mIoU is the mean of the 14 per-class IoUs.
main_text = {  # method: (semantic mIoU, semantic Acc)
    "LA": (67.6, 88.7),
    "LA+3D": (70.4, 89.7),
    "LA+PW": (66.6, 87.9),
    "LA+PW+CO": (76.8, 91.8),
    "LA+PW+CO+3D": (78.2, 92.4),
    "Full Model": (81.2, 93.1),
}
# Appendix per-class IoUs (Road, Park, Sdwlk, Terr, Bldg, Vegt, Car, Trler,
# Crvn, Gate, Wall, Fence, Box, Sky) plus reported mIoU/Acc.
appendix = {
    "LA": ([95.4, 34.0, 48.5, 66.6, 88.4, 82.8, 91.8, 54.2, 88.9, 61.7, 53.8, 52.0, 53.6, 89.6], 68.7, 89.1),
    "LA+3D": ([95.3, 48.9, 75.7, 66.6, 85.8, 81.5, 92.1, 56.1, 91.2, 68.3, 58.8, 45.7, 48.4, 88.7], 71.7, 90.1),
    "LA+PW": ([95.4, 26.5, 38.3, 66.2, 88.5, 83.5, 92.0, 56.9, 89.4, 66.2, 51.6, 50.0, 51.2, 89.8], 67.5, 88.2),
    "LA+PW+CO": ([95.5, 70.0, 82.5, 67.4, 89.8, 83.7, 92.4, 87.2, 89.0, 75.4, 57.9, 68.3, 60.0, 89.9], 79.2, 92.5),
    "LA+PW+CO+3D": ([95.1, 72.7, 84.0, 67.3, 90.3, 84.1, 92.2, 93.1, 90.8, 77.3, 63.0, 72.1, 56.7, 92.8], 80.8, 93.0),
    "Full Model": ([95.2, 72.9, 84.5, 67.9, 90.3, 84.2, 92.2, 93.4, 90.8, 78.8, 64.3, 73.1, 56.8, 92.8], 81.2, 93.1),
}
print("method | appendix mean-of-14 IoUs | appendix reported mIoU | main-text mIoU | main-text Acc | appendix Acc | mIoU diff (main-appendix)")
worst = 0.0
for name in ["LA", "LA+3D", "LA+PW", "LA+PW+CO", "LA+PW+CO+3D", "Full Model"]:
    perclass, app_miou, app_acc = appendix[name]
    mean_iou = sum(perclass) / len(perclass)
    main_miou, main_acc = main_text[name]
    diff = main_miou - app_miou
    worst = max(worst, abs(diff))
    print(f"{name} | {mean_iou:.2f} | {app_miou} | {main_miou} | {main_acc} | {app_acc} | {diff:+.1f}")
print(f"Appendix rows are internally consistent (mean of 14 IoUs rounds to reported mIoU),")
print(f"yet main-text vs appendix mIoU differ by up to {worst:.1f} points on identical static-object ablation rows.")
print("MISMATCH CONFIRMED" if worst > 0.5 else "NO MISMATCH")
