# Countermodel for Results - The medical perspective, claim C4.
# Systematic proxy bias: same true need, different recorded prior cost.
need_A = 1
need_B = 1
cost_A = 10
cost_B = 2
score_A = cost_A
score_B = cost_B
threshold = 5
pred_A = score_A >= threshold
pred_B = score_B >= threshold
ordinary_range = (0, 12)
systematic_flagged = not (ordinary_range[0] <= cost_A <= ordinary_range[1] and ordinary_range[0] <= cost_B <= ordinary_range[1])
# Random recording error: true feature 0 recorded as 12, training mean 0, sd 1.
recorded = 12
z = (recorded - 0) / 1
random_flagged = abs(z) > 3
print(f"same_need={need_A},{need_B} pred_A={pred_A} pred_B={pred_B}")
print(f"systematic_case_unusual_feature_flag={systematic_flagged}")
print(f"random_recording_error_z={z:.1f} flagged={random_flagged}")
