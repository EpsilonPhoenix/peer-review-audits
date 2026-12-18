# Standalone verification: the text states "each component is able to
# increase performance", but adding the pixel pairwise term PW alone to LA
# lowers both semantic mIoU and accuracy in BOTH reported versions of the
# static-object ablation (main text and appendix agree on the direction).
# Numbers hardcoded from the paper. No file reads.
# (semantic mIoU, semantic Acc, instance mIoU, instance Acc)
main_text = {
    "LA": (67.6, 88.7, 72.3, 86.7),
    "LA+PW": (66.6, 87.9, 72.9, 85.8),
}
appendix_semantic = {  # appendix semantic table only
    "LA": (68.7, 89.1),
    "LA+PW": (67.5, 88.2),
}
print("Main-text ablation table, LA -> LA+PW (adding PW alone):")
dm = main_text["LA+PW"][0] - main_text["LA"][0]
da = main_text["LA+PW"][1] - main_text["LA"][1]
di_m = main_text["LA+PW"][2] - main_text["LA"][2]
di_a = main_text["LA+PW"][3] - main_text["LA"][3]
print(f"  semantic mIoU {main_text['LA'][0]} -> {main_text['LA+PW'][0]} (delta {dm:+.1f})")
print(f"  semantic Acc  {main_text['LA'][1]} -> {main_text['LA+PW'][1]} (delta {da:+.1f})")
print(f"  instance mIoU {main_text['LA'][2]} -> {main_text['LA+PW'][2]} (delta {di_m:+.1f})")
print(f"  instance Acc  {main_text['LA'][3]} -> {main_text['LA+PW'][3]} (delta {di_a:+.1f})")
print("Appendix semantic ablation table, LA -> LA+PW (adding PW alone):")
am = appendix_semantic["LA+PW"][0] - appendix_semantic["LA"][0]
aa = appendix_semantic["LA+PW"][1] - appendix_semantic["LA"][1]
print(f"  semantic mIoU {appendix_semantic['LA'][0]} -> {appendix_semantic['LA+PW'][0]} (delta {am:+.1f})")
print(f"  semantic Acc  {appendix_semantic['LA'][1]} -> {appendix_semantic['LA+PW'][1]} (delta {aa:+.1f})")
hurt = (dm < 0 and da < 0 and am < 0 and aa < 0)
print("PW ALONE HURTS IN BOTH TABLES: " + ("CONFIRMED" if hurt else "NOT CONFIRMED"))
