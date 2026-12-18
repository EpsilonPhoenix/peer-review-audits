import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_ea508fc8e02c/data/papers/arxiv_2004_13408_25c18469e8")
paper_text = (root / "parsed/paper.md").read_text(encoding="utf-8")

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        print("SCRIPT FAILED", script, p.stdout, p.stderr)
        raise SystemExit(1)
    return p.stdout.strip()

script_a = r'''import numpy as np

# Paper's attention equation: h_t = sum_tau alpha(t,tau) * v_(t-tau)
# Case 1: the values being averaged have very different sizes.
alpha = np.array([0.9, 0.1])
values = np.array([0.1, 10.0])
contributions = alpha * values
print("alpha:", alpha.tolist())
print("values:", values.tolist())
print("alpha_times_value:", [round(float(x), 10) for x in contributions])
print("largest_alpha_index:", int(np.argmax(alpha)))
print("largest_contribution_index:", int(np.argmax(contributions)))

# Case 2: identical values, opposite attention patterns, same output.
same_values = np.array([5.0, 5.0])
alt_alpha = np.array([0.1, 0.9])
out1 = float(np.sum(alpha * same_values))
out2 = float(np.sum(alt_alpha * same_values))
print("identical_values_output_alpha_0.9_0.1:", out1)
print("identical_values_output_alpha_0.1_0.9:", out2)
print("outputs_equal:", out1 == out2)
'''

script_b = r'''from fractions import Fraction

# Exact enumeration, no sampling. U is an unmeasured confounder.
# P(U=1)=1/2; P(A=1|U=1)=9/10; P(A=1|U=0)=1/10; Y = A + 5*U.
# Potential-outcome effect of A is therefore exactly 1.
p_u = {1: Fraction(1, 2), 0: Fraction(1, 2)}
p_a1_given_u = {1: Fraction(9, 10), 0: Fraction(1, 10)}

def y_value(a, u):
    return Fraction(a + 5 * u)

# True effect
true_effect = sum(p_u[u] * (y_value(1, u) - y_value(0, u)) for u in (0, 1))

# Observed conditional means
num1 = Fraction(0); den1 = Fraction(0)
num0 = Fraction(0); den0 = Fraction(0)
for u in (0, 1):
    for a in (0, 1):
        p_a = p_a1_given_u[u] if a == 1 else 1 - p_a1_given_u[u]
        prob = p_u[u] * p_a
        y = y_value(a, u)
        if a == 1:
            num1 += prob * y; den1 += prob
        else:
            num0 += prob * y; den0 += prob
observed_diff = num1 / den1 - num0 / den0

# IPTW when U is unmeasured: the only observed propensity is constant
# P(A=1)=1/2, so weights are constant and cannot remove the bias.
e = Fraction(1, 2)
for label in ("check",):
    pass
w_num1 = Fraction(0); w_den1 = Fraction(0)
w_num0 = Fraction(0); w_den0 = Fraction(0)
for u in (0, 1):
    for a in (0, 1):
        p_a = p_a1_given_u[u] if a == 1 else 1 - p_a1_given_u[u]
        prob = p_u[u] * p_a
        y = y_value(a, u)
        if a == 1:
            w = prob / e
            w_num1 += w * y; w_den1 += w
        else:
            w = prob / (1 - e)
            w_num0 += w * y; w_den0 += w
iptw_estimate = w_num1 / w_den1 - w_num0 / w_den0

print("true_effect:", float(true_effect))
print("P(U1_given_A1):", float(Fraction(9, 10)))
print("P(U1_given_A0):", float(Fraction(1, 10)))
print("E[Y_given_A1]:", float(num1 / den1))
print("E[Y_given_A0]:", float(num0 / den0))
print("unadjusted_difference:", float(observed_diff))
print("iptw_constant_observed_propensity_estimate:", float(iptw_estimate))
print("bias:", float(iptw_estimate - true_effect))
'''

script_c = r'''# Toy definitions that separate the two units being scored.
# Saliency for prediction f(x)=theta*x at a test input: df/dx = theta (per input feature).
# Influence of training point i on test loss: -g_test * H^-1 * g_i (per training example),
# where g is the loss gradient with respect to theta and H is the loss Hessian.
theta = 0.5
# Two training points with the SAME input x=1 but different labels.
train = [(1.0, 2.0), (1.0, -2.0)]  # (x, y)
test = (1.0, 1.0)
H = sum(x * x for x, y in train)
g_test = theta * test[0] - test[1]
grads_train = [theta * x - y for x, y in train]
influences = [-g_test * (g / H) for g in grads_train]
saliency_df_dx = theta

print("theta:", theta)
print("Hessian_H:", H)
print("test_loss_gradient_g_test:", round(g_test, 10))
print("training_loss_gradients:", [round(g, 10) for g in grads_train])
print("influence_per_training_example:", [round(v, 10) for v in influences])
print("saliency_df_dx_per_input_feature:", round(saliency_df_dx, 10))
print("num_training_examples_scored:", len(influences))
print("num_input_features_scored:", 1)
'''

out_a = run(script_a)
out_b = run(script_b)
out_c = run(script_c)
print("=== A ==="); print(out_a)
print("=== B ==="); print(out_b)
print("=== C ==="); print(out_c)

quotes = [
 r"An analysis of attention weights can then be used to understand the relative importance of features at each time step.",
 r"where the authors used specific examples to show how the magnitudes of $\alpha(t, \tau)$ can indicate which time points were most significant for predictions.",
 r"\bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},",
 "using one set of networks to estimate treatment application probabilities, and a sequence-to-sequence model to learn unbiased predictions.",
 "Recently, several methods have emerged to train deep neural networks while adjusting for time-dependent confounding, based on extensions of statistical techniques and the design of new loss functions.",
 "allowing users to evaluate how different sets of actions can impact target trajectories.",
 r"Next, gradient-based method -- such as saliency maps \cite{saliency_maps, saliency_ts} and influence functions \cite{influence_functions} -- have been proposed, which analyse network gradients to determine which input features have the greatest impact on loss functions.",
]
for q in quotes:
    assert q in paper_text, f"QUOTE NOT FOUND: {q!r}"

submission = {
    "new_tickets": [
        {
            "violation_type": "math_derivation_error",
            "severity": "high",
            "title": "Attention weight size is treated as importance despite value-vector confounding",
            "headline": "Looking only at attention weights can point to the wrong past moment",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "summary": "The interpretability section says attention weights constrained to sum to one can be read as relative importance, and that larger weights indicate which past time points were most significant. That reading ignores the size of the values being averaged and any later processing. A past moment receiving 90% of the attention but carrying a tiny value can affect the output far less than a moment receiving 10% of the attention with a large value, and quite different attention patterns can produce the same output when values are similar. The size of an attention weight alone therefore does not establish how important that moment was for the prediction.",
            "anchors": [
                {"exact_quote": quotes[0], "location": "Interpretability With Time Series Data, paragraph on inherent interpretability with attention weights", "source_kind": "text"},
                {"exact_quote": quotes[1], "location": "Interpretability With Time Series Data, discussion of instance-wise attention studies", "source_kind": "text"},
                {"exact_quote": quotes[2], "location": "Attention Mechanisms, equation defining the attention output as a sum of weights times values", "source_kind": "text"},
            ],
            "math_or_logic_trace": "The paper defines the attention output as h_t = sum_tau alpha(t,tau) * v_(t-tau). Summing to one makes this a convex combination, but the contribution of a time point is alpha * v, not alpha alone, and downstream layers can rescale it further. Counterexample 1 in the verification script: alpha = [0.9, 0.1] and values = [0.1, 10.0] give contributions [0.09, 1.0], so the largest attention weight corresponds to the smallest contribution. Counterexample 2: with identical values [5.0, 5.0], alpha [0.9, 0.1] and alpha [0.1, 0.9] both give output 5.0, so opposite importance rankings are compatible with the same prediction. Hence alpha magnitude does not in general identify relative importance or significance; value magnitudes, downstream sensitivity and ablation checks would be needed, and no such caveat is given.",
            "verification_script": script_a,
            "verification_stdout": out_a,
            "related_flag_ids": []
        },
        {
            "violation_type": "identification_flaw",
            "severity": "high",
            "title": "Counterfactual forecasts are described as unbiased without the conditions that make causal claims possible",
            "headline": "Causal forecasts are presented as unbiased without stating when that is true",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "summary": "The counterfactual section describes a weighting method as learning unbiased predictions and presents model-based and balanced-representation methods as ways to adjust for time-dependent confounding, while never stating the conditions those methods need: all confounders must be measured over time, every treatment path considered must actually be possible for cases like the one being predicted, and the fitted models must be adequate. If an unmeasured factor such as disease severity affects both treatment and outcome, weighting or modelling the observed history alone can remain badly biased. Readers are invited to compare actions for decision-making without being warned when the comparison is not identified.",
            "anchors": [
                {"exact_quote": quotes[3], "location": "Counterfactual Predictions & Causal Inference Over Time, description of the weighting approach", "source_kind": "text"},
                {"exact_quote": quotes[4], "location": "Counterfactual Predictions & Causal Inference Over Time, opening of the methods discussion", "source_kind": "text"},
                {"exact_quote": quotes[5], "location": "Counterfactual Predictions & Causal Inference Over Time, introductory paragraph on scenario analysis", "source_kind": "text"},
            ],
            "math_or_logic_trace": "Inverse-probability weighting and G-computation identify counterfactual means only under sequential exchangeability given measured history (no unmeasured confounding), positivity for the treatment paths being compared, consistency, and adequate modelling; none of these conditions is stated anywhere in the counterfactual section. Exact-enumeration counterexample in the verification script: an unmeasured U with P(U=1)=0.5 affects treatment (P(A=1|U=1)=0.9, P(A=1|U=0)=0.1) and outcome Y=A+5U, so the true effect is 1.0. Because U is unmeasured, the propensity estimable from observed data is the constant 0.5, IPTW weights are constant, and the IPTW estimate is 5.0, a bias of 4.0. The unconditional wording 'learn unbiased predictions' is therefore false as stated; unbiasedness is conditional on assumptions the section omits.",
            "verification_script": script_b,
            "verification_stdout": out_b,
            "related_flag_ids": []
        },
        {
            "violation_type": "citation_misrepresentation",
            "severity": "low",
            "title": "Influence functions are misclassified as input-feature attribution",
            "headline": "A method for judging training examples is described as judging input features",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "summary": "The interpretability section groups saliency maps and influence functions together as gradient methods that determine which input features have the greatest impact on loss functions. Saliency maps do score input features, but influence functions score training examples: they estimate how upweighting or removing a particular training case would change the fitted parameters or a test loss. Treating an influence score as a feature-importance score misdirects anyone trying to explain a single prediction in terms of its inputs.",
            "anchors": [
                {"exact_quote": quotes[6], "location": "Interpretability With Time Series Data, paragraph on post-hoc interpretability techniques", "source_kind": "text"},
            ],
            "math_or_logic_trace": "Saliency is a derivative with respect to the inputs of one prediction, e.g. d f(x)/d x, so its unit is an input feature. The influence function for training point i on a test loss is -g_test^T H^-1 g_i, where g_i is the loss gradient of training point i, g_test is the test-loss gradient and H is the parameter Hessian, so its unit is a training example. The verification script computes both for a toy model f=theta*x with theta=0.5: saliency is the single per-feature value 0.5, while the two training points (same input x=1, labels 2 and -2) receive different influence scores, -0.375 and 0.625. One method cannot be redescribed as the other without changing what is being scored.",
            "verification_script": script_c,
            "verification_stdout": out_c,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the decision-support sections on interpretability and counterfactual prediction and checked each quantitative or causal statement against the paper's own attention equation.",
        "Triaged the deterministic forensics report (statcheck, grim, table checks and related checks: 0 flags) and confirmed the assigned sections contain no empirical tables, estimates or p-values to recompute.",
        "Ran a standalone numerical counterexample showing attention-weight ranking can reverse once the averaged values are included, and that different attention distributions can produce the same output.",
        "Ran an exact-fraction enumeration with an unmeasured confounder showing a weighting estimate based only on observed data remains biased (5.0 versus a true effect of 1.0), contradicting an unconditional unbiasedness reading.",
        "Computed toy saliency and influence-function gradients to confirm saliency scores input features whereas influence functions score training examples.",
        "Searched the full text for positivity, sequential exchangeability, no-unmeasured-confounding, consistency and overlap conditions in the counterfactual section and found none stated."
    ]
}

out_path = root / "analysis/pkt_6c7075eededf_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("Wrote", out_path)
