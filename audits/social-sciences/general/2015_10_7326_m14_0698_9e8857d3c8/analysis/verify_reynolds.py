import math
# Table 15 (printed), Reynolds worked example as printed in the paper.
# 50-year-old smoking woman without diabetes, family/parental history = No,
# systolic BP 155, total cholesterol 240, HDL 35, hsCRP varies by row.
# B = 0.0799*age + 3.137*ln(SBP) + 0.180*ln(hsCRP) + 1.382*ln(total)
#     - 1.72*ln(HDL) + 0.134*HbA1c(if diabetic) + 0.818(if smoker) + 0.438(if family history)
# risk (%) = [1 - 0.98634^(exp(B - 22.325))] * 100
hs_crp = [0.1, 0.5, 1.0, 3.0, 5.0, 8.0, 10.0, 20.0]
reported_risk = [4.9, 6.5, 7.4, 8.9, 9.7, 10.5, 10.9, 12.3]
for hs, rep in zip(hs_crp, reported_risk):
    B = (0.0799*50 + 3.137*math.log(155) + 0.180*math.log(hs)
         + 1.382*math.log(240) - 1.72*math.log(35)
         + 0.818)  # smoker; no diabetes term, no family-history term
    risk = (1 - 0.98634 ** math.exp(B - 22.325)) * 100
    print(f"hsCRP={hs}: B={B:.3f} calculated_risk={risk:.2f}% reported_risk={rep}%")
