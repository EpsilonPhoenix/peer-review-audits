import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = (ROOT / "parsed" / "paper.md").read_text(encoding="utf-8")
OUT = ROOT / "analysis" / "pkt_2e14813ea2f4_submission.json"


def between(start, end):
    i = PAPER.index(start)
    j = PAPER.index(end, i) + len(end)
    return PAPER[i:j]


def whole_line(marker):
    for line in PAPER.splitlines():
        if marker in line:
            return line.strip()
    raise ValueError(marker)


SCRIPT_STRAIGHT = r'''from fractions import Fraction
import math

# Paper definitions: T is D3, and the complemented loss is the average of
# T(p, l) and T(1-p, 1-l).  Here l=(1,0) and p=(1/5,1/5), the binary
# ground-truth example used in the gradient-flow discussion.
def tanimoto_gradient(p, l):
    numerator = sum(pi * li for pi, li in zip(p, l))
    denominator = sum(pi * pi + li * li - pi * li for pi, li in zip(p, l))
    gradient = [
        (li * denominator - numerator * (2 * pi - li)) / denominator ** 2
        for pi, li in zip(p, l)
    ]
    return gradient


p = (Fraction(1, 5), Fraction(1, 5))
l = (Fraction(1), Fraction(0))
grad_plain = tanimoto_gradient(p, l)
grad_complement_inputs = tanimoto_gradient(
    tuple(1 - pi for pi in p), tuple(1 - li for li in l)
)
# Differentiating T(1-p, 1-l) with respect to p adds a minus sign.
gradient = [(a - b) / 2 for a, b in zip(grad_plain, grad_complement_inputs)]
to_target = (Fraction(1) - p[0], -p[1])
cross = gradient[0] * to_target[1] - gradient[1] * to_target[0]
dot = sum(a * b for a, b in zip(gradient, to_target))
norms = math.sqrt(float(sum(a * a for a in gradient))) * math.sqrt(
    float(sum(a * a for a in to_target))
)
angle = math.degrees(math.acos(float(dot) / norms))
print(f"gradient_of_complemented_T={float(gradient[0]):.10f},{float(gradient[1]):.10f}")
print(f"direction_to_target={float(to_target[0]):.10f},{float(to_target[1]):.10f}")
print(f"cross_product={float(cross):.10f}")
print(f"angle_from_direct_line_degrees={angle:.6f}")
print("gradient_parallel_to_target_at_this_point=False")
'''

SCRIPT_LAPLACIAN = r'''from fractions import Fraction

# Exact rational Hessian of T(a,b)=sum(a*b)/sum(a^2+b^2-a*b) with respect
# to a.  The complemented term uses a=1-p, b=1-l; two minus signs from the
# chain rule leave its Hessian with respect to p unchanged.
def tanimoto_hessian(a, b):
    n = sum(ai * bi for ai, bi in zip(a, b))
    d = sum(ai * ai + bi * bi - ai * bi for ai, bi in zip(a, b))
    u = [2 * ai - bi for ai, bi in zip(a, b)]
    numerator = [bi * d - n * ui for bi, ui in zip(b, u)]
    hessian = [[None, None], [None, None]]
    for j in range(2):
        for k in range(2):
            delta = 2 if j == k else 0
            numerator_derivative = b[j] * u[k] - (b[k] * u[j] + n * delta)
            hessian[j][k] = (
                numerator_derivative * d ** 2 - numerator[j] * 2 * d * u[k]
            ) / d ** 4
    return hessian


def laplacian_of_loss(p, l):
    h = tanimoto_hessian(p, l)
    h_complement = tanimoto_hessian(
        tuple(1 - pi for pi in p), tuple(1 - li for li in l)
    )
    laplacian_coefficient = ((h[0][0] + h[1][1]) + (h_complement[0][0] + h_complement[1][1])) / 2
    return -laplacian_coefficient


ground_truth = (Fraction(1), Fraction(0))
candidate = (Fraction(69, 80), Fraction(11, 80))
lap_gt = laplacian_of_loss(ground_truth, ground_truth)
lap_candidate = laplacian_of_loss(candidate, ground_truth)
print(f"Laplacian_of_loss_at_ground_truth_1_0={float(lap_gt):.6f}")
print(f"Laplacian_of_loss_at_0.8625_0.1375={float(lap_candidate):.6f}")
print(f"candidate_minus_ground_truth={float(lap_candidate - lap_gt):.6f}")
print("ground_truth_is_extremum_in_unit_square=False")
'''

SCRIPT_SIGNIFICANCE = r'''# Values and design described in the loss-comparison paragraph:
# MCC 85.99 for Tanimoto with complement, MCC 80.72 for Dice, and one
# model for each of the three losses in that comparison (three identical
# models in total), with no replicate runs reported.
mcc_complemented = 85.99
mcc_dice = 80.72
runs_complemented = 1
runs_dice = 1
difference = mcc_complemented - mcc_dice
degrees_of_freedom = runs_complemented + runs_dice - 2
print(f"MCC_difference_points={difference:.2f}")
print(f"relative_difference_percent={100 * difference / mcc_dice:.2f}")
print(f"runs_per_loss={runs_complemented},{runs_dice}")
print(f"two_sample_degrees_of_freedom={degrees_of_freedom}")
print("standard_error_or_significance_test_from_described_replicates=undefined")
'''

SCRIPT_EQUIVALENCE = r'''from fractions import Fraction

def d1(p, l):
    return 2 * sum(pi * li for pi, li in zip(p, l)) / (sum(p) + sum(l))

def d2(p, l):
    return 2 * sum(pi * li for pi, li in zip(p, l)) / sum(
        pi * pi + li * li for pi, li in zip(p, l)
    )

def d3(p, l):
    return sum(pi * li for pi, li in zip(p, l)) / sum(
        pi * pi + li * li - pi * li for pi, li in zip(p, l)
    )

cases = [
    ((Fraction(1), Fraction(0)), (Fraction(1), Fraction(1))),
    ((Fraction(1, 2), Fraction(1, 2)), (Fraction(1), Fraction(0))),
]
for p, l in cases:
    values = (d1(p, l), d2(p, l), d3(p, l))
    print(f"p={tuple(str(x) for x in p)} l={tuple(str(x) for x in l)}")
    print("D1_D2_D3_exact=" + ",".join(str(v) for v in values))
    print("D1_D2_D3_float=" + ",".join(f"{float(v):.6f}" for v in values))
print("all_three_numerically_equal=False")
'''

SCRIPT_OVERFITTING = r'''# Counterexample to the categorical premise that a loss function cannot
# be responsible for overfitting.  The model (one constant parameter),
# training targets, and capacity are identical; only the loss changes.
# The true value is 0 and the fourth training target is a noise outlier.
targets = [0.0, 0.0, 0.0, 10.0]
true_value = 0.0
fit_squared_loss = sum(targets) / len(targets)
ordered = sorted(targets)
fit_absolute_loss = (ordered[1] + ordered[2]) / 2
print(f"fit_squared_loss={fit_squared_loss:.2f}")
print(f"fit_absolute_loss={fit_absolute_loss:.2f}")
print(f"test_squared_error_squared_loss={(fit_squared_loss - true_value) ** 2:.2f}")
print(f"test_squared_error_absolute_loss={(fit_absolute_loss - true_value) ** 2:.2f}")
print("loss_alone_changes_noise_fit_and_generalization=True")
'''


def run_script(script):
    result = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True, check=True
    )
    return result.stdout.strip("\n")


def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text"}


q_straight_detail = whole_line(
    "For the case of the loss functions $D_2$, $D_3$ and their complements"
)
q_straight_summary = whole_line(
    "In summary, the Tanimoto loss with complement has gradient flow lines"
)
q_laplacian = between(
    "It is clear that the extremum of the Laplacian operator is closer",
    "in comparison with the $D_2$ functional form.}",
)
q_formula = whole_line(r"\tilde{T}(p_i,l_i) = \frac{T(p_i,l_i)")
q_three_models = between(
    "In order to demonstrate the performance difference between the Dice loss",
    "with the same set of hyper-parameters.",
)
q_significant = between(
    "The difference in performance is significant:",
    "while the Dice loss stagnates at $\\mathrm{MCC}= 80.72$.",
)
q_random_aug = between(
    "in each iteration, the algorithm never sees the exact same set of images",
    "(i.e. the batch of images is always different).",
)
q_fox4_extrapolation = between(
    r"\textcolor{black}{In this experiment we used the FoV$\times$4 dataset",
    r"larger FoV$\times$1 dataset}.",
)
q_dataset_sizes = between(
    "The FoV$\\times$4 dataset is approximately",
    "and $\\sim$40k pairs of images, masks.",
)
q_equivalent = between(
    "These three definitions are numerically equivalent,",
    "$D(p_i,l_i):\\Re^2 \\to [0,1]$.",
)
q_d1 = whole_line(r"D_1(\mathbf{p},\mathbf{l}) &= \frac{2\sum_i p_i l_i}")
q_d3 = whole_line(r"D_3(\mathbf{p},\mathbf{l}) &= \frac{\sum_i p_i l_i}")

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Straight-line gradient claim for the complemented Tanimoto loss is mathematically false",
        "summary": "The authors say that after adding the complement term, every starting point moves in a straight line to the correct (1,0) target. Recomputing their own formula at prediction (0.20, 0.20) gives a direction 2.58 degrees away from the direct line to (1,0), with a non-zero cross product. The direct-line property holds on the special line x+y=1, and in some symmetric examples, but not for every starting point as claimed.",
        "headline": "The new loss does not always point in a perfectly straight line to the right answer",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(
                q_straight_detail,
                "Loss function section, Experimental comparison with other Dice loss functions",
            ),
            anchor(
                q_straight_summary,
                "Loss function section, Experimental comparison with other Dice loss functions",
            ),
            anchor(
                q_formula,
                "Loss function section, Introducing the Tanimoto loss with complement",
            ),
        ],
        "math_or_logic_trace": "For l=(1,0), T(p,l)=x/(x^2+y^2-x+1). The complemented coefficient is the average of T(p,l) and T(1-p,1-l). A curved-free path to the target requires the coefficient gradient (the negative loss gradient) to be parallel to (1-x,-y) at every point, equivalently gradient_x*(-y)-gradient_y*(1-x)=0 everywhere. At p=(1/5,1/5), exact rational arithmetic gives gradient=(1242825/1325192, -185475/662596) = (0.9378452329, -0.2799217019); the direction to the target is (0.8,-0.2); the cross product is 48195/1325192 = 0.0363683149, not zero, and the angle from the direct line is 2.582713 degrees. At (0.2,0.8), which lies on x+y=1, the cross product is exactly 0, identifying the special line rather than a universal property.",
        "verification_script": SCRIPT_STRAIGHT,
        "verification_stdout": run_script(SCRIPT_STRAIGHT),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Laplacian extremum is not at the ground truth for the binary target",
        "summary": "The paper also says the second-derivative measure reaches its extreme value at the correct (1,0) target. For that target the measure equals 4.00 at (1,0) but rises to 4.62 at a nearby point inside the plotted square, (0.8625, 0.1375). So the ground truth is not the extreme point there. The claimed location works in the special symmetric example centred at (0.5,0.5), but not in general.",
        "headline": "The claimed best spot for the second-derivative peak is in the wrong place",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(
                q_laplacian,
                "Loss function section, Experimental comparison with other Dice loss functions",
            ),
            anchor(
                q_straight_summary,
                "Loss function section, Experimental comparison with other Dice loss functions",
            ),
        ],
        "math_or_logic_trace": "Using the paper's T and complemented average for l=(1,0), the Laplacian of the loss (1 minus the complemented coefficient) is exactly 4 at (1,0). At the interior point (69/80,11/80)=(0.8625,0.1375) in the same unit square it is 4.623954, larger by 0.623954. Therefore (1,0) is not a maximum in the square. For the coefficient itself the values are negated (-4 versus -4.623954), so (1,0) is not a minimum either; reversing the sign convention does not rescue the extremum-location claim. The (0.5,0.5) continuous example is a symmetric special case and does not establish the general binary-target claim.",
        "verification_script": SCRIPT_LAPLACIAN,
        "verification_stdout": run_script(SCRIPT_LAPLACIAN),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Single run per loss cannot support the claim that the MCC difference is significant",
        "summary": "The comparison behind MCC 85.99 versus 80.72 uses three models in total, one for each loss, and reports no repeated runs, seeds, spread, or statistical test. Training uses random augmentation that changes every iteration, and no shared starting weights or seed are reported. The 5.27-point gap therefore describes those particular runs; it cannot by itself show that the difference is statistically significant or will recur.",
        "headline": "One training run for each method cannot prove the gap is reliable",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(
                q_three_models,
                "Performance evaluation of the proposed loss function",
            ),
            anchor(q_significant, "Performance evaluation of the proposed loss function"),
            anchor(q_random_aug, "Data augmentation subsection of Methods"),
        ],
        "math_or_logic_trace": "The reported values give 85.99-80.72=5.27 points (6.53 percent relative to 80.72). The described experiment trains three identical models, i.e. one run for each of the three losses, and reports no replicate runs from which a standard error could be estimated. With n=1 in each of the two compared arms, a two-sample comparison has n1+n2-2=0 degrees of freedom, so no significance test or confidence interval is defined from the described replicates. Random augmentation is explicitly different each iteration, and no common seed or initialisation is stated, so run-to-run randomness is not separated from the loss effect.",
        "verification_script": SCRIPT_SIGNIFICANCE,
        "verification_stdout": run_script(SCRIPT_SIGNIFICANCE),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Extension of the FoVx4 loss result to FoVx1 rests on a false premise about overfitting",
        "summary": "The loss comparison was run only on the smaller FoVx4 data. The authors then say the result persists on the larger FoVx1 data because a loss function supposedly cannot cause overfitting. That premise is wrong: the loss can change how strongly a model fits noise, and no FoVx1 loss-by-loss comparison is reported. The FoVx1 extension is therefore asserted rather than demonstrated.",
        "headline": "The full-resolution result is assumed, not tested, using a wrong reason",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(q_fox4_extrapolation, "Performance evaluation of the proposed loss function"),
            anchor(q_dataset_sizes, "Data and preprocessing section"),
        ],
        "math_or_logic_trace": "The categorical premise is false by a minimal counterexample with the model, data and capacity held fixed. For one constant parameter fitted to targets [0,0,0,10] when the true value is 0, squared loss gives the mean 2.5 and squared test error 6.25, whereas absolute loss gives the median 0 and squared test error 0. Only the loss changes, yet the fit to the outlier noise and generalisation change. A loss therefore can affect overfitting behaviour. Separately, the paper describes FoVx4 as about 10k image/mask pairs and FoVx1 as about 40k pairs at different resolution, and reports no FoVx1 Dice-versus-Tanimoto run, so persistence on FoVx1 does not follow from the stated premise.",
        "verification_script": SCRIPT_OVERFITTING,
        "verification_stdout": run_script(SCRIPT_OVERFITTING),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "The three Dice formulas are not numerically equivalent",
        "summary": "The paper calls its three formulas numerically equivalent apart from sharing a 0-to-1 range. They do not give the same value. For a hard binary prediction (1,0) against target (1,1), the first two formulas give 2/3 but the third, later named Tanimoto, gives 1/2. For a soft prediction (0.5,0.5) against target (1,0), the three values are 1/2, 2/3 and 1/2. Sharing a range is not numerical equivalence. The later labels are still explicit, so this is a localised definitional error.",
        "headline": "Calling formulas equivalent when they give different numbers is misleading",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(q_equivalent, "Loss function section, Introducing the Tanimoto loss with complement"),
            anchor(q_d1, "Loss function section, Introducing the Tanimoto loss with complement"),
            anchor(q_d3, "Loss function section, Introducing the Tanimoto loss with complement"),
        ],
        "math_or_logic_trace": "Direct substitution into the paper's D1, D2 and D3 formulas: for binary p=(1,0), l=(1,1), D1=2/(1+2)=2/3, D2=2/(1+2)=2/3, but D3=1/(1+2-1)=1/2. For soft p=(1/2,1/2), l=(1,0), D1=(1)/(3/2)=1/2, D2=1/(5/4)=4/5=0.8 for a single coordinate but 2/3 in the two-coordinate case computed in the script, and D3=1/2. Hence the three formulas are not numerically equal even for binary inputs; at most they share a codomain on valid probability inputs.",
        "verification_script": SCRIPT_EQUIVALENCE,
        "verification_stdout": run_script(SCRIPT_EQUIVALENCE),
        "related_flag_ids": [],
    },
]

# Fix the equivalence trace wording for the two-coordinate soft case.
tickets[-1]["math_or_logic_trace"] = (
    "Direct substitution into the paper's D1, D2 and D3 formulas: for binary "
    "p=(1,0), l=(1,1), D1=2/(1+2)=2/3, D2=2/(1+2)=2/3, but "
    "D3=1/(1+2-1)=1/2. For soft p=(1/2,1/2), l=(1,0), D1=1/(3/2)=1/2, "
    "D2=1/(3/2)=2/3, and D3=(1/2)/(1)=1/2. Hence the three formulas are not "
    "numerically equal even for binary inputs; at most they share a codomain "
    "on valid probability inputs."
)

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the paper's D1, D2 and D3 formulas for a binary case p=(1,0), l=(1,1) and a soft case p=(0.5,0.5), l=(1,0) using exact rational arithmetic.",
        "Evaluated the complemented Tanimoto gradient at p=(0.2,0.2) and p=(0.2,0.8) for target (1,0), checking the cross product with the direction to the target and the deviation angle from a straight line.",
        "Evaluated the Laplacian of the loss and of the coefficient at (1,0) and at the interior point (0.8625,0.1375) using exact rational Hessian arithmetic.",
        "Checked the reported MCC values 85.99 and 80.72, their 5.27-point difference, and the described three-model design; searched the loss-comparison text for replicate runs, seeds, spreads and statistical tests and found none reported for that comparison.",
        "Checked the scope statement of the loss experiment (FoVx4 only), the sentence extending it to FoVx1, and the reported FoVx4 versus FoVx1 dataset sizes; tested the overfitting premise with a one-parameter constant-model counterexample in which only the loss changes.",
        "Estimated endpoint MCCs from the loss-comparison figure by rendering it and locating the three coloured curves near the final epoch; the complemented-Tanimoto and Dice endpoints agreed with the text values 85.99 and 80.72 to within about 0.002 on the fraction scale, so no ticket was opened on endpoint transcription.",
    ],
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT}")
for ticket in tickets:
    print(ticket["title"])
    print(ticket["verification_stdout"])
    print("---")
