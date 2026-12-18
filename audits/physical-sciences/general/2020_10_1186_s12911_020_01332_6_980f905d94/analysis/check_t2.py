# Countermodel for Results - The patient perspective.
# True risk depends on exercise E and unmeasured health factor U.
# In observed data E equals U, so a predictive model can fit perfectly
# while reversing the effect of intervening on E alone.
def true_risk(E, U):
    return 20 - 5 * E + 10 * U
def model_risk(E):
    return 20 + 5 * E
train = [(0, 0), (1, 1)]
errors = [model_risk(E) - true_risk(E, U) for E, U in train]
model_effect = model_risk(1) - model_risk(0)
true_effect = true_risk(1, 0) - true_risk(0, 0)
print(f"training_model_errors={errors}")
print(f"model_simulated_effect={model_effect:+d}")
print(f"true_intervention_effect_at_U0={true_effect:+d}")
print(f"discrepancy={model_effect - true_effect:+d}")
