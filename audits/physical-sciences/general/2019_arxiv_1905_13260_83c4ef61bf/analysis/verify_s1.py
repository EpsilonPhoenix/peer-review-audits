# Values hard-coded from Table 1 (ImageNet-1000) and Table 2 (Celeb-10000) in the paper.
bic = [94.1, 92.5, 89.6, 89.1, 85.7, 83.2, 80.2, 77.5, 75.0, 73.2]
eeil = [95.0, 95.5, 86.0, 77.5, 71.0, 68.0, 62.0, 59.8, 55.0, 52.0]
icarl = [90.0, 83.0, 77.5, 70.5, 63.0, 57.5, 53.5, 50.0, 48.0, 44.0]
print(f"ImageNet final: BiC-EEIL = {73.2-52.0:.2f} points (text claims 18.5)")
print(f"ImageNet final: BiC-iCaRL = {73.2-44.0:.2f} points (text claims 26.5)")
print(f"ImageNet mean BiC = {sum(bic)/10:.2f}, EEIL = {sum(eeil)/10:.2f}, iCaRL = {sum(icarl)/10:.2f}")
print(f"ImageNet average gain vs EEIL = {sum(bic)/10-sum(eeil)/10:.2f} points (text claims 11.1)")
print(f"ImageNet average gain vs iCaRL = {sum(bic)/10-sum(icarl)/10:.2f} points (text claims 19.7)")
bic_celeb = [95.90, 96.65, 96.68, 96.16, 95.43, 94.45, 93.35, 91.90, 90.18, 87.98]
icarl_celeb = [94.31, 94.26, 91.09, 86.88, 81.06, 77.45, 75.29, 71.34, 68.78, 65.56]
print(f"Celeb final: BiC-iCaRL = {87.98-65.56:.2f} points (text claims 22.4)")
print(f"Celeb average gain = {sum(bic_celeb)/10-sum(icarl_celeb)/10:.2f} points (text claims 13.2; nearest tenth is 13.3)")
