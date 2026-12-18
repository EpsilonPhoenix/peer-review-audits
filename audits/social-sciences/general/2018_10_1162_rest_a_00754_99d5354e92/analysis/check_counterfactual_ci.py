import math

# Section 4.3 / Appendix Table A14 / Appendix Table A3 Panel B values:
# beta for VA/H = 0.352 (SE 0.144), beta for VA = 0.358 (SE 0.144).
# Appendix Table A14 mean losses: VA/H 15.8% robot-using, 5.1% all industries;
# VA 16.0% robot-using, 5.2% all industries. Period is 14 years (1993-2007).
# Approximation stated here: rescale the implied mean log loss in proportion
# to beta (the counterfactual log change for each cell is beta*(q-q0) in
# Section 4.3), apply the implied all-industry share (all/robot loss), then
# convert the all-industry percentage loss to log points per year over 14 years.

def annual_pp(beta, se, loss_robot_pct, loss_all_pct):
    share = loss_all_pct / loss_robot_pct
    logloss_robot0 = -math.log(1 - loss_robot_pct / 100)
    out = []
    for label, b in [("beta-1.96SE", beta - 1.96 * se), ("beta point", beta), ("beta+1.96SE", beta + 1.96 * se)]:
        k = b / beta
        loss_robot = 1 - math.exp(-k * logloss_robot0)
        loss_all = share * loss_robot
        pp_year = -math.log(1 - loss_all) / 14 * 100
        out.append((label, b, loss_robot * 100, loss_all * 100, pp_year))
    return out

for outcome, beta, se, lr, la in [
    ("VA/H", 0.352, 0.144, 15.8, 5.1),
    ("VA", 0.358, 0.144, 16.0, 5.2),
]:
    print(outcome)
    for label, b, loss_r, loss_a, pp in annual_pp(beta, se, lr, la):
        print(f"  {label}: beta={b:.3f} robot_loss={loss_r:.2f}% all_loss={loss_a:.2f}% annual_pp={pp:.3f}")

print("At the point estimates the annual figures are about 0.37-0.38 pp/year,")
print("but the beta 95pct interval alone maps to roughly 0.08 to 0.65 pp/year.")
