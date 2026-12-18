import math
# Numbers/formula from the paper's CIoU Loss section:
# V = (4/pi^2) * (arctan(w^gt/h^gt) - arctan(w/h))^2
# alpha = 0 if IoU < 0.5, else V / ((1-IoU) + V)
# Paper simulation aspect-ratio sets include 4:1, 1:1 and 1:4.
def aspect_v(gt_ratio, pred_ratio):
    return 4 / math.pi**2 * (math.atan(gt_ratio) - math.atan(pred_ratio))**2

for gt_ratio, pred_ratio in [(4.0, 1.0), (4.0, 0.25), (2.0, 0.5)]:
    v = aspect_v(gt_ratio, pred_ratio)
    left_term = 0.0  # IoU just below 0.5: alpha = 0
    alpha_at_half = v / ((1 - 0.5) + v)  # IoU = 0.5: second branch applies
    right_term = alpha_at_half * v
    print(f"gt w/h={gt_ratio:g} pred w/h={pred_ratio:g}: V={v:.6f} "
          f"aspect term just below IoU=0.5 is {left_term:.6f}, "
          f"at IoU=0.5 is {right_term:.6f}, jump={right_term-left_term:.6f}")
